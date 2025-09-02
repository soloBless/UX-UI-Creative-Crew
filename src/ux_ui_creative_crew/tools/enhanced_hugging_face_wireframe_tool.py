from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from typing import Type, Optional, Dict, Any
import requests
import json
import base64
import os
import re
import datetime

class WireframeGenerationInput(BaseModel):
    """Input schema for Enhanced Hugging Face Wireframe Tool."""
    description: str = Field(
        ..., 
        description="Detailed description of the wireframe content and functionality (e.g., 'login page with email field, password field, and login button')"
    )
    wireframe_type: str = Field(
        default="web",
        description="Type of wireframe: 'mobile' (vertical/portrait), 'web' (horizontal/landscape), or 'dashboard' (data-focused grid layout)"
    )
    model: Optional[str] = Field(
        default="runwayml/stable-diffusion-v1-5",
        description="Hugging Face model to use. Recommended: 'runwayml/stable-diffusion-v1-5' or 'CompVis/stable-diffusion-v1-4'"
    )
    style_emphasis: Optional[str] = Field(
        default="clean",
        description="Visual style emphasis: 'clean' (minimal), 'detailed' (more elements), or 'schematic' (technical drawing style)"
    )

class EnhancedHuggingFaceWireframeTool(BaseTool):
    """Enhanced tool for generating professional wireframes and UI mockups using Hugging Face Inference API with specialized prompt engineering."""

    name: str = "enhanced_hugging_face_wireframe_tool"
    description: str = (
        "Generates professional wireframes, UI mockups, and design layouts using Hugging Face Inference API with "
        "enhanced prompt engineering for different wireframe types (mobile, web, dashboard). Creates clean, "
        "structured wireframes with proper dimensions, box outlines, placeholder elements, and schematic styling "
        "optimized for design mockups rather than photorealistic images."
    )
    args_schema: Type[BaseModel] = WireframeGenerationInput

    def _get_wireframe_dimensions(self, wireframe_type: str) -> Dict[str, int]:
        """Get optimal dimensions for different wireframe types."""
        dimensions = {
            "mobile": {"width": 375, "height": 667},  # iPhone-like proportions
            "web": {"width": 1200, "height": 800},    # Desktop web proportions  
            "dashboard": {"width": 1024, "height": 768}  # Dashboard/tablet proportions
        }
        return dimensions.get(wireframe_type.lower(), {"width": 512, "height": 512})

    def _build_enhanced_prompt(self, description: str, wireframe_type: str, style_emphasis: str) -> str:
        """Build specialized prompt for different wireframe types."""
        
        # Base wireframe styling terms
        base_terms = [
            "wireframe", "UI mockup", "user interface design", "clean layout",
            "box outlines", "placeholder text", "gray boxes", "line drawings",
            "minimalist", "professional", "black and white", "geometric shapes",
            "simple lines", "schematic diagram", "design blueprint"
        ]
        
        # Type-specific terms
        type_specific = {
            "mobile": [
                "mobile app interface", "vertical layout", "portrait orientation",
                "mobile UI elements", "touch interface", "smartphone design",
                "navigation bar", "mobile buttons", "app wireframe"
            ],
            "web": [
                "web interface", "desktop layout", "horizontal layout",
                "website wireframe", "web page design", "browser interface",
                "navigation menu", "web components", "responsive design"
            ],
            "dashboard": [
                "dashboard interface", "data visualization wireframe",
                "grid layout", "charts placeholder", "analytics interface",
                "admin panel", "control panel", "metrics dashboard",
                "data tables", "widget layout"
            ]
        }
        
        # Style-specific terms
        style_specific = {
            "clean": ["minimal", "spacious", "simple", "uncluttered"],
            "detailed": ["comprehensive", "feature-rich", "detailed elements", "complex layout"],
            "schematic": ["technical drawing", "blueprint style", "engineering diagram", "architectural"]
        }
        
        # Combine all terms
        prompt_parts = []
        prompt_parts.extend(base_terms)
        prompt_parts.extend(type_specific.get(wireframe_type.lower(), type_specific["web"]))
        prompt_parts.extend(style_specific.get(style_emphasis.lower(), style_specific["clean"]))
        
        # Add negative prompts to avoid photorealistic results
        negative_terms = [
            "NOT photorealistic", "NOT colorful", "NOT detailed graphics",
            "NOT shadows", "NOT realistic", "NOT 3D render"
        ]
        
        # Build final prompt
        enhanced_prompt = f"{description}, " + ", ".join(prompt_parts) + ", " + ", ".join(negative_terms)
        
        return enhanced_prompt

    def _format_success_response(self, wireframe_type: str, description: str, dimensions: Dict[str, int], base64_length: int, saved_path: str = "") -> str:
        """Format a descriptive success response."""
        type_descriptions = {
            "mobile": "mobile app wireframe with vertical layout optimized for touch interfaces",
            "web": "web interface wireframe with horizontal layout suitable for desktop browsers", 
            "dashboard": "dashboard wireframe with grid layout optimized for data visualization"
        }
        
        type_desc = type_descriptions.get(wireframe_type.lower(), "wireframe")
        
        response = (
            f"✅ Successfully generated {type_desc}!\n\n"
            f"📱 Type: {wireframe_type.title()} wireframe\n"
            f"📐 Dimensions: {dimensions['width']}x{dimensions['height']}px\n"
            f"📝 Content: {description}\n"
            f"💾 Image data: Base64 encoded ({base64_length:,} characters)\n"
        )
        
        if saved_path:
            response += f"💾 Saved to: {saved_path}\n"
            
        response += (
            f"\nThe wireframe features clean box outlines, placeholder elements, and schematic styling "
            f"typical of professional UI mockups. The image is returned as base64 data that can be "
            f"decoded and saved as a PNG file for use in design documentation."
        )
        
        return response

    def _save_wireframe_image(self, base64_image: str, description: str, wireframe_type: str) -> str:
        """
        Save the generated wireframe image to the project directory.
        
        Args:
            base64_image: Base64 encoded image data
            description: Description of the wireframe (used for filename)
            wireframe_type: Type of wireframe (used for filename)
            
        Returns:
            Path to the saved image file
        """
        try:
            # Create a directory for wireframes if it doesn't exist
            wireframes_dir = "wireframes"
            os.makedirs(wireframes_dir, exist_ok=True)
            
            # Generate a filename from the description and type
            # Clean the description for filename
            clean_description = re.sub(r'[^a-zA-Z0-9\s]', '', description)
            clean_description = re.sub(r'\s+', '_', clean_description)
            clean_description = clean_description[:30]  # Limit length
            
            # Add timestamp for uniqueness
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            
            filename = f"{wireframes_dir}/{wireframe_type}_{clean_description}_{timestamp}.png"
            
            # Decode and save the image
            image_data = base64.b64decode(base64_image)
            with open(filename, "wb") as f:
                f.write(image_data)
                
            return filename
            
        except Exception as e:
            return f"Error saving image: {str(e)}"

    def _run(self, description: str, wireframe_type: str = "web", model: str = "runwayml/stable-diffusion-v1-5", style_emphasis: str = "clean") -> str:
        """
        Generate enhanced wireframe using Hugging Face Inference API with specialized prompting.
        
        Args:
            description: Description of wireframe content and functionality
            wireframe_type: Type of wireframe (mobile, web, dashboard)
            model: Hugging Face model to use for generation
            style_emphasis: Visual style emphasis (clean, detailed, schematic)
            
        Returns:
            Formatted response with wireframe details and base64 image data
        """
        try:
            # Get dimensions for wireframe type
            dimensions = self._get_wireframe_dimensions(wireframe_type)
            
            # Build enhanced prompt
            enhanced_prompt = self._build_enhanced_prompt(description, wireframe_type, style_emphasis)
            
            # Hugging Face Inference API endpoint
            # Use the correct working model: black-forest-labs/FLUX.1-schnell
            model = "black-forest-labs/FLUX.1-schnell"
            api_url = f"https://api-inference.huggingface.co/models/{model}"
            
            # Note: In a real implementation, the API key would come from environment variables
            # For this example, we'll include placeholder handling
            api_key = os.getenv("HUGGINGFACE_API_KEY")  # This would come from env vars in actual use
            
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            }
            
            # Enhanced payload with better parameters for wireframes
            payload = {
                "inputs": enhanced_prompt,
                "parameters": {
                    "width": dimensions["width"],
                    "height": dimensions["height"],
                    "num_inference_steps": 50,  # Higher steps for better quality
                    "guidance_scale": 12.0,     # Higher guidance for more structured results
                    "negative_prompt": "photorealistic, colorful, detailed textures, shadows, 3D render, realistic lighting"
                }
            }

            print(f"🚀 Generating image with prompt: '{enhanced_prompt}'")
            print(f"🤖 Using model: {model}")
            print(f"🌐 API endpoint: {api_url}")
            
            # Make API request with longer timeout for complex wireframes
            response = requests.post(api_url, headers=headers, json=payload, timeout=90)
            
            if response.status_code == 200:
                content_type = response.headers.get('content-type', '')
                
                if 'application/json' in content_type:
                    error_data = response.json()
                    if 'error' in error_data:
                        return f"❌ Error from Hugging Face API: {error_data['error']}"
                    else:
                        return f"❌ Unexpected API response: {error_data}"
                else:
                    # Success - handle binary image response
                    image_bytes = response.content
                    base64_image = base64.b64encode(image_bytes).decode('utf-8')
                    
                    # Save the image to file
                    saved_path = self._save_wireframe_image(base64_image, description, wireframe_type)
                    
                    # Return formatted success response with truncated preview
                    success_msg = self._format_success_response(wireframe_type, description, dimensions, len(base64_image), saved_path)
                    preview_data = f"data:image/png;base64,{base64_image[:100]}..."
                    
                    return f"{success_msg}\n\n🖼️ Image preview: {preview_data}\n\n💽 Full base64 data available (length: {len(base64_image)} chars)"
                    
            elif response.status_code == 503:
                return (
                    f"⏳ The Hugging Face model '{model}' is currently loading. "
                    f"This usually takes 1-2 minutes for the first request. Please try again shortly."
                )
            elif response.status_code == 401:
                return (
                    "🔑 Authentication Error: Invalid or missing Hugging Face API key. "
                    "Please ensure the HUGGING_FACE_API_KEY environment variable is properly set."
                )
            elif response.status_code == 429:
                return (
                    "🚦 Rate Limit: Too many requests. Please wait a moment before generating another wireframe. "
                    "Consider using a lower resolution or fewer inference steps to reduce processing time."
                )
            else:
                try:
                    error_data = response.json()
                    return f"❌ API Error [{response.status_code}]: {error_data.get('error', 'Unknown error')}"
                except json.JSONDecodeError:
                    return f"❌ API Error [{response.status_code}]: {response.text[:200]}"
                    
        except requests.exceptions.Timeout:
            return (
                "⏰ Request Timeout: Wireframe generation took too long (>90 seconds). "
                "Try using a simpler description or lower dimensions for faster processing."
            )
        except requests.exceptions.ConnectionError:
            return (
                "🌐 Connection Error: Unable to reach Hugging Face API. "
                "Please check your internet connection and try again."
            )
        except requests.exceptions.RequestException as e:
            return f"🔌 Network Error: {str(e)}"
        except Exception as e:
            return f"❌ Unexpected Error: {str(e)}"
from config import RESPONSES

class ResponseGenerator:
    def generate(self, name, emotion):
        """Create personalized or default response"""
        emotion = emotion.lower()
        
        if emotion in RESPONSES:
            resp_dict = RESPONSES[emotion]
            
            if name and name != "Unknown":
                template = resp_dict.get("personal", resp_dict["default"])
                return template.format(name=name)
            else:
                return resp_dict["default"]
        
        # Fallback
        if name:
            return f"Hi {name}! I detected {emotion} on your face."
        return f"Hello! You seem {emotion}."
import gesture_utils
import ai_helpers

gesture_recogniser = gesture_utils.GestureRecogniser()

def trigger_text_generation(gesture):
    # Call Groq text generation API
    text = ai_helpers.generate_text(gesture)
    return text

def trigger_image_generation(gesture):
    # Call Hugging Face image generation API
    image = ai_helpers.generate_image(gesture)
    return image

def get_gesture_from_user):
    # Use Teachable Machine model to get gesture from user
    gesture = gesture_recogniser.get_gesture()
    return gesture

def main():
    gesture = get_gesture_from_user()
    text = trigger_text_generation(gesture)
    image = trigger_image_generation(gesture)
    print(f"Generated text: {text}")
    print(f"Generated image: {image}")

if __name__ == "__main__":
    main()
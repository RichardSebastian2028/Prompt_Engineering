from google import genai
import config

client = genai.Client(api_key=config.GEMINI_API_KEY)

def generate_text(prompt):
    response = client.models.generate_content(
        model = 'gemini-2.0-flash',
        contents = prompt
    )
    return response.text

def silly_prompt():
    print("Welcome to the Silly Prompt Generator!")
    print("In this activity, we will learn about ""Clarity and Specificity"" and ""Contextual Information"" in crafting prompts for AI.")
    print("\n Let's start with a vague prompt, making it more specific and the adding context.")


    # Step 1: Vague Prompt Creation
    vague_prompt = input("\nStep 1: Please enter a vague prompt (e.g., 'Tell me about space.'): ")

    #Generate response for vague prompt
    print(f"\nGenerating response for the vague prompt: '{vague_prompt}'...")
    vague_response = generate_text(vague_prompt)
    print("\nAI's response to the vague prompt:")
    print(vague_response)

    # Step 2: Specific Prompt Creation
    specific_prompt = input("\nStep 2: Now, please make the prompt more specific (e.g., 'Tell me about the planets in our solar system.'): ")

    #Generate response for specific prompt
    print(f"\nGenerating response for the specific prompt: '{specific_prompt}'...")
    specific_response = generate_text(specific_prompt)
    print("\nAI's response to the vague prompt:")
    print(specific_response)

    # Step 3: Contextual Prompt Creation
    context_prompt = input("\nStep 3: Finally, add some context to the specific prompt (e.g., 'As a science teacher, explain the planets in " \
    "our solar system to a group of 10-year-old students.'): ")

    #Generate response for contextual prompt
    print(f"\nGenerating response for the vaspecificgue prompt: '{context_prompt}'...")
    contextual_response = generate_text(context_prompt)
    print("\nAI's response to the vague prompt:")
    print(specific_response)

    # Reflection Questions
    print("\nReflection Questions:")
    print("1. How did the specificity of the prompt affect the AI's response?")
    print("2. How did adding context change the quality and relevance of the AI's response?")
    print("3. What did you learn about the importance of clarity and context in prompt engineering?")


# Run the interaction tutorial
silly_prompt()
import argparse
from prompt_generator.generator import PromptGenerator

def main():
    parser = argparse.ArgumentParser(
        description="The Apex AI Prompt Engineering Catalyst"
    )
    parser.add_argument(
        "idea",
        type=str,
        help="The simple idea or concept to be expanded into a detailed prompt.",
    )
    args = parser.parse_args()

    generator = PromptGenerator()
    prompt = generator.generate(args.idea)

    print(prompt)

if __name__ == "__main__":
    main()

import unittest
from prompt_generator.generator import PromptGenerator

class TestPromptGenerator(unittest.TestCase):
    def setUp(self):
        self.generator = PromptGenerator()

    def _assert_prompt_contains_all_parts(self, prompt, base_prompt):
        self.assertTrue(prompt.startswith(base_prompt))
        self.assertTrue(any(context in prompt for context in self.generator.environmental_contexts))
        self.assertTrue(any(style in prompt for style in self.generator.styles))
        self.assertTrue(any(composition in prompt for composition in self.generator.compositions))
        self.assertTrue(any(lighting in prompt for lighting in self.generator.lightings))
        self.assertTrue(any(color_palette in prompt for color_palette in self.generator.color_palettes))
        self.assertTrue(any(texture in prompt for texture in self.generator.textures))
        self.assertTrue(any(action in prompt for action in self.generator.actions))
        self.assertTrue(any(spec in prompt for spec in self.generator.technical_specs))
        self.assertTrue(any(negative in prompt for negative in self.generator.negative_prompts))
        self.assertTrue(any(refinement in prompt for refinement in self.generator.refinements))

    def test_generate_known_idea(self):
        idea = "a futuristic city"
        prompt = self.generator.generate(idea)
        base_prompt = self.generator.canned_responses[idea]
        self._assert_prompt_contains_all_parts(prompt, base_prompt)

    def test_generate_unknown_idea(self):
        idea = "a mysterious forest"
        prompt = self.generator.generate(idea)
        base_prompt = f"A detailed, evocative, and creative description of: {idea}"
        self._assert_prompt_contains_all_parts(prompt, base_prompt)

if __name__ == '__main__':
    unittest.main()

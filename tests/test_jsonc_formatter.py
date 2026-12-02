import unittest
import sys
import os

# Add parent directory and lib to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'lib')))
from jsonc_formatter import format_json5

class TestJsoncFormatter(unittest.TestCase):
    def test_empty_string_value(self):
        text = '{\n    "profile": {\n        "enterprise_label": ""\n    }\n}'
        formatted = format_json5(text, indent=4)
        self.assertIn('"enterprise_label": ""', formatted)

    def test_complex_sample(self):
        text = '''{
            profile: {
                info_cache: {
                    Default: {
                        active_time: 1796207075.88341,
                        ai_subscription_tier: 0,
                        avatar_icon: "chrome://theme/IDR_PROFILE_AVATAR_26",
                        background_apps: false,
                        default_avatar_fill_color: -2890755,
                        default_avatar_stroke_color: -16166200,
                        enterprise_label: "", 
                        force_signin_profile_locked: false
                    }
                }
            }
        }'''
        formatted = format_json5(text, indent=4)
        self.assertIn('"enterprise_label": ""', formatted)
        self.assertNotIn('}', formatted.split('"enterprise_label":')[1].split('\n')[0])

if __name__ == '__main__':
    unittest.main()

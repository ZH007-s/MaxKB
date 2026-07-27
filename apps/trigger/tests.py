from django.test import SimpleTestCase

from trigger.handler.impl.task.application_task import get_field_value


class GetFieldValueTestCase(SimpleTestCase):
    def test_missing_reference_uses_default_value(self):
        value = {'source': 'reference', 'value': ['body', 'missing']}

        result = get_field_value(value, {'body': {}}, 'string', False, 'fallback', 'field')

        self.assertEqual(result, 'fallback')

    def test_missing_optional_reference_returns_none(self):
        value = {'source': 'reference', 'value': ['body', 'missing']}

        result = get_field_value(value, {'body': {}}, 'string', False, None, 'field')

        self.assertIsNone(result)

    def test_missing_required_reference_raises_required_error(self):
        value = {'source': 'reference', 'value': ['body', 'missing']}

        with self.assertRaisesRegex(Exception, 'field is required'):
            get_field_value(value, {'body': {}}, 'string', True, None, 'field')

    def test_empty_custom_boolean_uses_false_default(self):
        value = {'source': 'custom', 'value': ''}

        result = get_field_value(value, {}, 'boolean', True, False, 'field')

        self.assertIs(result, False)

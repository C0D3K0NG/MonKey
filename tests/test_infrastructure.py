import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from build import build

class InfrastructureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.basic = json.loads((ROOT / 'infra' / 'beginner.json').read_text())
        cls.advanced = json.loads(build().read_text())

    def test_upgrade_preserves_shared_logical_resources(self):
        for logical in ('Detector', 'AlertTopic', 'EmailSubscription'):
            self.assertEqual(self.basic['Resources'][logical], self.advanced['Resources'][logical])
        self.assertEqual(self.basic['Parameters'], self.advanced['Parameters'])

    def test_archive_controls_and_retention(self):
        bucket = self.advanced['Resources']['ArchiveBucket']
        self.assertEqual(bucket['DeletionPolicy'], 'Retain')
        self.assertTrue(all(bucket['Properties']['PublicAccessBlockConfiguration'].values()))
        self.assertEqual(bucket['Properties']['BucketEncryption']['ServerSideEncryptionConfiguration'][0]['ServerSideEncryptionByDefault']['SSEAlgorithm'], 'AES256')
        self.assertEqual(bucket['Properties']['LifecycleConfiguration']['Rules'][0]['ExpirationInDays'], 7)

    def test_function_source_matches_canonical_file(self):
        source = self.advanced['Resources']['Processor']['Properties']['Code']['ZipFile']
        self.assertEqual(source, (ROOT / 'src' / 'handler.py').read_text())
        compile(source, 'index.py', 'exec')

    def test_failure_routes_exist(self):
        resources = self.advanced['Resources']
        target = resources['FindingRule']['Properties']['Targets'][0]
        self.assertIn('DeadLetterConfig', target)
        self.assertIn('OnFailure', resources['ProcessorAsyncConfig']['Properties']['DestinationConfig'])
        for alarm in ('ProcessorErrorAlarm', 'QueueBacklogAlarm'):
            self.assertIn('AlarmActions', resources[alarm]['Properties'])

    def test_runtime_role_does_not_have_wildcard_actions(self):
        policy = self.advanced['Resources']['ProcessorRole']['Properties']['Policies'][0]['PolicyDocument']
        for statement in policy['Statement']:
            self.assertTrue(all('*' not in action for action in statement['Action']))
            self.assertNotIn('*', statement['Resource'])

if __name__ == '__main__':
    unittest.main()

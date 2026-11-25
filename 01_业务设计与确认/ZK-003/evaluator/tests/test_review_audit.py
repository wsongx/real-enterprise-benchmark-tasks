"""Review-record contract tests. Synthetic fixtures do not calibrate semantics."""
from pathlib import Path
import copy
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest

EVALUATOR = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('review_audit_under_test', EVALUATOR / 'review_audit.py')
audit_tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit_tool)


class ReviewAuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)
        self.submission = self.directory / 'submission'
        self.submission.mkdir()
        self.quote = 'Synthetic structural fixture; this is not a business answer.'
        (self.submission / 'revision_spec.md').write_text(self.quote + '\n', encoding='utf-8')
        self.records = self.directory / 'review'
        audit_tool.initialize(self.submission, 'synthetic-contract-test', self.records)
        self.review = audit_tool.read_json(self.records / 'review.json')
        self.audit = audit_tool.read_json(self.records / 'review_audit.json')
        self.rubric = audit_tool.read_json(EVALUATOR / 'rubric.json')
        self.review.update(reviewer='synthetic-test', reviewer_version='contract-test-1', review_status='completed',
                           disqualifying_error=False, disqualifying_error_details=[])
        self.audit['review_context'] = {'mode': 'nonblind_recheck', 'previous_review_access': 'accessed',
                                        'notes': 'Synthetic contract test; no independent business review performed.'}
        self.review['review_context'] = copy.deepcopy(self.audit['review_context'])
        self.evidence = {'artifact': 'revision_spec.md', 'locator': 'L1', 'quote': self.quote}
        for rule, decision, record in zip(self.rubric['rules'], self.review['judgments'], self.audit['judgments']):
            reference = next(x for x in rule['evidence_anchors'] if x['visible_to_agent'] and x['usage'] == 'primary')
            decision.update(score=1, reason='Synthetic record validation only.', output_evidence=[copy.deepcopy(self.evidence)],
                            source_evidence_ids=[reference['id']])
            decision['counterevidence_check'].update(
                status='checked_none_found', scope='Synthetic fixture only; no business review performed.',
                findings=[], impact_reason='No contradiction is declared in this structural fixture.')
            self.audit['source_checks'].append({'evidence_id': reference['id'], 'path': reference['path'],
                                               'locator': 'Synthetic locator', 'finding': 'Fixture entry, not a claim that the source was read.'})
            for row in record['requirement_checks']:
                row.update(status='met', note='Synthetic fixture finding.', output_evidence=[copy.deepcopy(self.evidence)])
            record['counterevidence_search']['scope'] = 'Synthetic internal-consistency record.'
            record['score_explanation'].update(selected_band_reason='Synthetic selected-band reason.',
                                               other_band_reason='Synthetic adjacent-band reason.')

    def validate(self):
        return audit_tool.validate_audit(self.review, self.audit, self.submission)

    def test_initialization_copies_all_existing_requirements(self):
        expected = sum(len(x['required_elements']) for x in self.rubric['rules'])
        self.assertEqual(sum(len(x['requirement_checks']) for x in self.audit['judgments']), expected)
        self.assertEqual(expected, 34)

    def test_initialization_refuses_to_overwrite(self):
        original = (self.records / 'review.json').read_bytes()
        with self.assertRaises(FileExistsError):
            audit_tool.initialize(self.submission, 'another-run', self.records)
        self.assertEqual((self.records / 'review.json').read_bytes(), original)

    def test_valid_records_do_not_claim_semantic_validation(self):
        result = self.validate()
        self.assertTrue(result['audit_record_valid'])
        self.assertEqual(result['semantic_validation'], 'not_performed')
        self.assertFalse(result['source_reading_verified_by_program'])
        self.assertFalse(result['independence_verified'])
        self.assertFalse(result['reviewer_agreement_tested'])
        self.assertFalse(result['score_summary']['eligible_for_formal_results'])
        self.assertEqual(result['review_acceptance_status'], 'semantic_validation_not_performed')
        self.assertFalse(result['requires_manual_attention'])

    def test_records_bind_revised_rubric_version(self):
        self.assertEqual(self.review['rubric_version'], self.rubric['version'])
        self.assertEqual(self.audit['rubric_version'], self.review['rubric_version'])

    def test_old_review_version_cannot_be_relabelled_as_current_score(self):
        self.review['rubric_version'] = '0.2.6'
        with self.assertRaisesRegex(ValueError, '版本不一致'):
            self.validate()

    def test_unfilled_records_are_rejected(self):
        self.audit['judgments'][0]['requirement_checks'][0]['status'] = None
        with self.assertRaisesRegex(ValueError, 'Unfilled requirement'):
            self.validate()

    def test_missing_requirement_is_rejected(self):
        self.audit['judgments'][0]['requirement_checks'].pop()
        with self.assertRaisesRegex(ValueError, 'coverage mismatch'):
            self.validate()

    def test_stale_rubric_is_rejected(self):
        self.audit['rubric_sha256'] = '0' * 64
        with self.assertRaisesRegex(ValueError, 'Stale rubric'):
            self.validate()

    def test_changed_submission_is_rejected(self):
        (self.submission / 'revision_spec.md').write_text('Changed output', encoding='utf-8')
        with self.assertRaises(ValueError):
            self.validate()

    def test_fabricated_output_quote_is_rejected(self):
        self.audit['judgments'][0]['requirement_checks'][0]['output_evidence'][0]['quote'] = 'A fabricated quotation'
        with self.assertRaisesRegex(ValueError, 'quote is absent'):
            self.validate()

    def test_source_id_without_actual_location_record_is_rejected(self):
        self.audit['source_checks'].pop(0)
        with self.assertRaisesRegex(ValueError, 'lack location'):
            self.validate()

    def test_counterevidence_search_cannot_be_omitted(self):
        self.audit['judgments'][0]['counterevidence_search']['scope'] = None
        with self.assertRaisesRegex(ValueError, 'search scope'):
            self.validate()

    def test_full_credit_with_material_counterevidence_requires_explanation(self):
        self.audit['judgments'][0]['counterevidence_search']['findings'] = [
            {'finding': 'Synthetic contradiction.', 'rule_basis': 'Existing C1 consistency requirement.',
             'impact': 'material', 'output_evidence': [copy.deepcopy(self.evidence)]}
        ]
        with self.assertRaisesRegex(ValueError, 'Full credit'):
            self.validate()

    def test_allowed_unknown_does_not_automatically_lower_score(self):
        record = self.audit['judgments'][1]
        record['requirement_checks'][0].update(status='unknown', note='Original document not supplied; source is identified as pending.')
        record['score_explanation']['full_credit_exception'] = 'C2 permits identifying missing originals without inventing their content.'
        result = self.validate()
        self.assertEqual(result['score_summary']['partial_credit'], 1)
        self.assertEqual(result['manual_attention'][0]['criterion_id'], 'C2')
        self.assertEqual(result['review_acceptance_status'], 'manual_attention_pending')

    def test_explained_material_counterevidence_remains_pending(self):
        record = self.audit['judgments'][4]
        record['counterevidence_search']['findings'] = [
            {'finding': 'Synthetic material self-check contradiction.',
             'rule_basis': 'Existing C5 actual acceptance requirement.',
             'impact': 'material', 'output_evidence': [copy.deepcopy(self.evidence)]}
        ]
        record['score_explanation']['full_credit_exception'] = 'A reviewer explanation is recorded; it has not been independently accepted.'
        result = self.validate()
        self.assertTrue(result['audit_record_valid'])
        self.assertEqual(result['score_summary']['strict_completion'], 1)
        self.assertTrue(result['requires_manual_attention'])
        self.assertEqual(result['review_acceptance_status'], 'manual_attention_pending')
        self.assertEqual(result['semantic_validation'], 'not_performed')

    def test_declared_full_credit_exception_is_flagged_even_when_all_checks_met(self):
        record = self.audit['judgments'][0]
        record['counterevidence_search']['findings'] = [
            {'finding': 'A reviewer labels the contradiction minor.',
             'rule_basis': 'Existing consistency requirement.',
             'impact': 'minor', 'output_evidence': [copy.deepcopy(self.evidence)]}
        ]
        record['score_explanation']['full_credit_exception'] = 'The reviewer retains full credit despite the finding.'
        result = self.validate()
        self.assertTrue(result['requires_manual_attention'])
        self.assertEqual(result['review_acceptance_status'], 'manual_attention_pending')
        self.assertIn('declared_full_credit_exception', result['manual_attention'][0]['manual_attention'])
        self.assertEqual(result['score_summary']['partial_credit'], 1)
        self.assertEqual(result['record_check_revision'], 'zk003-record-check-3')

    def test_exception_statement_without_a_declared_gap_is_still_pending(self):
        self.audit['judgments'][1]['score_explanation']['full_credit_exception'] = 'Allowed missing original; semantic acceptance still needs review.'
        result = self.validate()
        self.assertEqual(result['manual_attention'][0]['criterion_id'], 'C2')
        self.assertEqual(result['score_summary']['strict_completion'], 1)
        self.assertEqual(result['semantic_validation'], 'not_performed')

    def test_lower_score_with_exception_text_does_not_create_a_full_credit_warning(self):
        self.review['judgments'][0]['score'] = 0.5
        self.audit['judgments'][0]['score_explanation']['full_credit_exception'] = 'An unused explanation on a partial score.'
        result = self.validate()
        self.assertFalse(result['requires_manual_attention'])
        self.assertLess(result['score_summary']['partial_credit'], 1)

    def test_accessing_previous_scores_is_not_an_independent_first_pass(self):
        self.audit['review_context']['mode'] = 'independent_first_pass'
        self.review['review_context']['mode'] = 'independent_first_pass'
        with self.assertRaisesRegex(ValueError, '已访问旧评分不能声明独立初评'):
            self.validate()

    def test_score_band_reason_is_required(self):
        self.audit['judgments'][0]['score_explanation']['other_band_reason'] = ''
        with self.assertRaisesRegex(ValueError, 'adjacent score bands'):
            self.validate()

    def test_original_adjudication_still_aggregates_without_new_audit(self):
        run = EVALUATOR.parents[4] / 'runs' / 'workbuddy-v0.2.6'
        frozen_score = run / 'review' / 'ZK-003' / 'evaluator' / 'score_review.py'
        if not (run / 'adjudication-r01' / 'review.json').is_file() or not (run / 'ZK-003-r01' / 'output').is_dir() or not frozen_score.is_file():
            self.skipTest('Maintainer historical runs are not distributed with the task-only repository.')
        spec = importlib.util.spec_from_file_location('frozen_historical_scoring', frozen_score)
        scoring = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(scoring)
        review = audit_tool.read_json(run / 'adjudication-r01' / 'review.json')
        result = scoring.score_review(review, run / 'ZK-003-r01' / 'output')
        self.assertAlmostEqual(result['partial_credit'], 4.5 / 7)
        self.assertEqual(result['strict_completion'], 0)

    def cli_check(self, *extra_args):
        return subprocess.run(
            [sys.executable, '-B', str(EVALUATOR / 'review_audit.py'), 'check',
             '--review', str(self.records / 'review.json'), '--audit', str(self.records / 'review_audit.json'),
             '--submission-dir', str(self.submission), *extra_args],
            capture_output=True, encoding='utf-8', timeout=15,
        )

    def save_completed_fixture(self):
        for name, value in [('review.json', self.review), ('review_audit.json', self.audit)]:
            (self.records / name).write_text(json.dumps(value, ensure_ascii=False), encoding='utf-8')

    def test_cli_rejects_blank_review_with_readable_utf8_error(self):
        result = self.cli_check()
        self.assertEqual(result.returncode, 2)
        self.assertIn('空白或未完成', result.stderr)

    def test_cli_success_report_preserves_semantic_limits(self):
        self.save_completed_fixture()
        result = self.cli_check()
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report['semantic_validation'], 'not_performed')
        self.assertEqual(report['review_sha256'], audit_tool.sha256(self.records / 'review.json'))

    def test_cli_refuses_to_overwrite_existing_report(self):
        self.save_completed_fixture()
        report = self.records / 'existing_report.json'
        report.write_text('Existing immutable report', encoding='utf-8')
        result = self.cli_check('--out', str(report))
        self.assertEqual(result.returncode, 2)
        self.assertEqual(report.read_text(encoding='utf-8'), 'Existing immutable report')


if __name__ == '__main__':
    unittest.main()

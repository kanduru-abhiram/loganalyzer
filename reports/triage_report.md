# QA Triage Report

| Test | Category | Confidence | Reason |
|------|----------|------------|--------|
| tests/test_checkout.py::test_checkout_total_calculation | Real Bug | 0.98 | Failure reproduced consistently across every run. |
| tests/test_checkout.py::test_payment_gateway_timeout | Flaky | 0.88 | Test passes and fails across runs without consistent behaviour. |
| tests/test_search.py::test_search_returns_results | Flaky | 0.88 | Test passes and fails across runs without consistent behaviour. |
| tests/test_profile.py::test_user_profile_update | Flaky | 0.82 | Test passes and fails across runs without consistent behaviour. |
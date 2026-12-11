# Platform test adapters

The runner consumes fresh JUnit XML, .NET TRX, axe JSON or Lighthouse JSON and checks specified test identities. It does not install frameworks, discover arbitrary product controls, or run a device lab. Choose tools from project dependencies and existing CI; do not introduce them without authorization. Tests below are integration recipes, not executed platform validation.

| Surface | Framework / report | Required actual assertions |
|---|---|---|
| Web | Playwright/Cypress JUnit; axe-core JSON | navigation, every action, focus, guards, state, persisted effects; manual WCAG |
| .NET/API/desktop | xUnit/NUnit/MSTest TRX or JUnit | business logic, API permissions, idempotency, persistence, errors; UI automation for desktop |
| iOS | XCTest/XCUITest, reviewed xcresult to JUnit conversion | native camera/permission, VoiceOver, device and dynamic type; raw xcresult/manual evidence |
| Android | Espresso/UI Automator JUnit | permissions, back, screen sizes, TalkBack/device checks |
| Desktop | FlaUI/Appium/WinAppDriver using test framework JUnit/TRX | keyboard/focus, DPI, windows and error recovery |
| PDF | actual generator + assertions and render review, JUnit | text/order/tables, pagination, totals, overflow, tagged structure where required |
| Excel | actual exported file + assertions, JUnit | data types, formulas, values, formats, totals, access control |
| Performance | native measurements with assertions or Lighthouse JSON | predeclared audit thresholds, meaningful task timings and representative conditions |
| Visual regression | Playwright/native screenshot comparison reported in JUnit/TRX | declared baseline and reviewed differences; actual renders |
| Security/privacy | project integration/security tests, JUnit/TRX | unauthorized access, minimal data, log/retention, negative tests |

JUnit identity is classname.name (or name without classname); TRX identity is UnitTestResult testName. Run a focused suite: zero tests, duplicates, failure, skip or disabled tests are blocking. For axe-json expected_tests are axe rule IDs with nonempty passing nodes; violations and incomplete checks block that automatic case; separate manual checks are required, not a blanket WCAG claim. Lighthouse-json uses expected_tests audit IDs and thresholds mapping each ID to a score between 0 and 1; no runtime error accepted. Do not interpret a performance score as task success or a complete accessibility audit.

A trusted wrapper should read FLOW_FIRST_REPORT and direct the real framework to write there. For example Python subprocess.run(["pytest","--junitxml",os.environ["FLOW_FIRST_REPORT"],"tests/test_workflow.py"],check=True). For .NET use dotnet test with a TRX logger and report location, move the actual fresh output to FLOW_FIRST_REPORT if needed. Do not generate dummy result files. Keep raw reports and actual assertions linked. Manual/real-device/user tests are not interchangeable with mock reports.

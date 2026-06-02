# Account Takeover Detection Architecture

```mermaid
flowchart TD
    A[Mobile App / Web Portal / API Channel] --> B[Authentication & Session Telemetry]
    B --> C[Device Intelligence Layer]
    B --> D[Behavioral Biometrics Layer]
    B --> E[Transaction & Account Activity Stream]
    C --> F[Streaming Fraud Analytics]
    D --> F
    E --> F
    F --> G[AI Risk Scoring Engine]
    G --> H[Explainability Layer]
    G --> I{Adaptive Decision Engine}
    I -->|Low Risk| J[Allow Session]
    I -->|Medium Risk| K[Step-Up Authentication]
    I -->|High Risk| L[Block / Terminate Session]
    I -->|Investigate| M[Fraud Analyst Queue]
    H --> M
    G --> N[Monitoring & Drift Detection]
    N --> O[Governance & Audit Logs]
```

## Architecture Description
The platform collects authentication events, login attempts, MFA outcomes, device fingerprints, IP reputation, geolocation, session activity, transaction events, and behavioral biometric telemetry.

Device intelligence evaluates browser, OS, mobile device, proxy, emulator, geolocation, and network signals. Behavioral biometrics evaluates typing cadence, mouse movement, scrolling, touch gestures, navigation patterns, and session timing.

The risk scoring engine combines device, behavioral, authentication, transaction, and network features to generate real-time account takeover risk scores. The adaptive decision engine allows normal activity, triggers step-up authentication, blocks high-risk sessions, or routes cases to fraud analysts.

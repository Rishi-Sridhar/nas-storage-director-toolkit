# Feature tour and demo setup

Storage Director coordinates storage capacity, placement and transfer recovery between storage pools, Arr consumers and a download client. The web overview and Android display below use synthetic data.

~~~mermaid
flowchart LR
    Intake["Arr request or completed event"] --> Director["Capacity, policy and release checks"]
    Director --> Pools["Eligible storage pools"]
    Client["Download client"] --> Director
    Director --> Ledger["Reservations, transfers and outcomes"]
    Ledger --> Views["Web and Android operator views"]
~~~

## Explore the demo

Use Node.js 22 and npm. Run `npm ci` and `npm run dev` in `ui/`. Run `npm run build` for a static production bundle. The demo API uses fixed mock responses, so it needs no NAS or application credentials.

In a full deployment, configure the real read/write scope and protected paths on the coordinator, then connect Arr and download services. See the [deployment example](deployment-example.md), [runbook](runbook.md), and [safety model](safety-model.md).

### Android overview

![Storage Director Android emulator using the built-in demo data](images/android.jpg)

The web image is a synthetic browser capture. The Android image is a debug emulator capture using built-in mock data. Both capture types retain the Storage Director contributors' attribution.

"""Template definitions used by SoloStack Dashboard."""

TEMPLATE_MAP = {
    "web2": {
        "summary": {
            "focus": "day-to-day tooling and micro services",
            "stack": ["Flask", "Postgres", "Playwright"],
        },
        "story": [
            "Documented the daily driver features that keep our dashboard in sync.",
            "Noted the next helper scripts that could polish reporting exports.",
        ],
    },
    "web3": {
        "summary": {
            "focus": "on-chain monitoring and wallet utilities",
            "stack": ["Rust", "Wasm", "ethers.js"],
        },
        "story": [
            "Outlined how the mock wallet data will be generated for demos.",
            "Hand-wrote the gas cost estimations to keep the narrative grounded.",
        ],
    },
}

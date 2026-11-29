# ⚡ OmniForge Studio

<p align="center">
  <b>Universal Zero-Bloat Developer Workbench & Client-Side Mock Engine</b><br>
  <i>Build, mock, format, hash, and inspect schemas with 0 dependencies. Runs entirely inside the browser or lightweight edge runners.</i>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License MIT">
  <img src="https://img.shields.io/badge/Zero-Dependencies-emerald.svg" alt="Zero Dependencies">
  <img src="https://img.shields.io/badge/Platform-Web%20%7C%20Edge-purple.svg" alt="Platform">
  <img src="https://img.shields.io/badge/CI-Passing-brightgreen.svg" alt="CI">
</p>

---

## 🌟 Why OmniForge?
Most developer tools either require heavy desktop installations (Docker, Electron) or leak sensitive payloads to untrusted remote APIs. **OmniForge** is built for extreme speed and privacy:
- **100% Client-Side Execution:** Your tokens, regex strings, and JSON schemas never leave your machine.
- **In-Memory Mock API Server:** Intercept and test REST calls with zero external servers.
- **TypeScript & Schema Inference:** Paste JSON and get ready-to-use TypeScript interfaces instantly.
- **WebCrypto Engine:** High-performance SHA-256 / Base64 / JWT payload parsing directly via the browser's hardware crypto API.
- **Cron Expression Matrix:** Real-time cron schedule calculation and simulation.

---

## 🚀 Quick Start

### Option 1: Browser (Standalone)
Simply open `index.html` in any browser. No installation or build steps required!

### Option 2: Local Server
```bash
python server.py
# Open http://127.0.0.1:8080
```

---

## 🛠 Core Feature Modules
1. **Mock API Interceptor:** Configure custom GET/POST/DELETE mock routes with simulated latency and response validation.
2. **JSON Schema Studio:** Instant formatter, minifier, and TypeScript type generator.
3. **Cron Matrix:** Quartz/POSIX expression parser with human-readable explanations and upcoming schedule timeline.
4. **V8 Regex Engine:** Real-time regex testing with flag customization and named capture group breakdown.
5. **WebCrypto & JWT:** Decode JWT claims and calculate cryptographic hashes without internet connection.

---

## 📜 License
Distributed under the **MIT License**. Created with ❤️ by [brovzlom361-design](https://github.com/brovzlom361-design).

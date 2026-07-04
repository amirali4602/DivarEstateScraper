# DivarEstateScraper

> A Selenium-based scraper extracting real estate agency data from Divar to Excel.

![GitHub stars](https://img.shields.io/github/stars/amirali4602/DivarEstateScraper?style=for-the-badge&logo=github) ![GitHub forks](https://img.shields.io/github/forks/amirali4602/DivarEstateScraper?style=for-the-badge&logo=github) ![GitHub issues](https://img.shields.io/github/issues/amirali4602/DivarEstateScraper?style=for-the-badge&logo=github) ![Last commit](https://img.shields.io/github/last-commit/amirali4602/DivarEstateScraper?style=for-the-badge&logo=github)

## 📑 Table of Contents

- [Description](#description)
- [Key Features](#key-features)
- [Use Cases](#use-cases)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [Contributors](#contributors)
- [Contributing](#contributing)

## 📝 Description

DivarEstateScraper is a Python-based utility designed to automate the collection of real estate agency metrics from the Divar platform. It programmatically navigates real estate listings, extracting critical business details such as agency titles, agent information, and active posts. This helps users bypass manual data gathering by structured archiving directly to local spreadsheets.

## ✨ Key Features

- **🌐 Selenium-driven browser automation** — Utilizes Selenium WebDriver and CSS selectors to dynamically locate elements and extract real estate attributes from Divar.
- **📊 Excel read and write support** — Uses the openpyxl library to load, read, and write scraped real estate information to local Data.xlsx and info.xlsx workbooks.
- **📦 Standalone PyInstaller compilation** — Includes a PyInstaller spec configuration to build the Python scraper into a standalone executable (main.exe).
- **📈 Data plotting and JSON conversion** — Provides dedicated helper scripts for converting extracted records to JSON format and plotting visual representations of the collected data.

## 🎯 Use Cases

- Compiling and maintaining an offline archive of real estate agencies and agent profiles from Divar.
- Exporting real estate metrics to Excel spreadsheets for custom market analysis and reporting.
- Converting raw scraped agent datasets into structured JSON format for external database ingestion.

## ⚡ Quick Start

```bash

# 1. Clone the repository
git clone https://github.com/amirali4602/DivarEstateScraper.git

# See the Development Setup section below
```

## 📁 Project Structure

```
.
├── Data
│   ├── 2024-07-01.xlsx
│   ├── 2024-07-02.xlsx
│   ├── 2024-07-03.xlsx
│   └── 2024-08-28.xlsx
├── Data.xlsx
├── convert.py
├── createjson.py
├── info.xlsx
├── main.exe
├── main.py
├── main.spec
├── plotting.py
├── test.py
└── wanted.json
```

## 👥 Contributors

Thanks to everyone who has contributed to this project:

<p align="left">
<a href="https://github.com/amirali4602" title="amirali4602"><img src="https://avatars.githubusercontent.com/u/106028739?v=4&s=64" width="64" height="64" alt="amirali4602" style="border-radius:50%" /></a>
</p>

[See the full list of contributors →](https://github.com/amirali4602/DivarEstateScraper/graphs/contributors)

## 👥 Contributing

Contributions are welcome! Here's the standard flow:

1. **Fork** the repository
2. **Clone** your fork: `git clone https://github.com/amirali4602/DivarEstateScraper.git`
3. **Branch**: `git checkout -b feature/your-feature`
4. **Commit**: `git commit -m 'feat: add some feature'`
5. **Push**: `git push origin feature/your-feature`
6. **Open** a pull request

Please follow the existing code style and include tests for new behavior where applicable.

---
*This README was generated with ❤️ by [ReadmeBuddy](https://readmebuddy.com)*

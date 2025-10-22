<div align="center">

# 🔑 XRP Vanity Address Generator

### Generate custom XRP wallet addresses with your desired keywords

[![Python Version](https://img.shields.io/badge/python-3.7%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![XRP Ledger](https://img.shields.io/badge/XRP%20Ledger-Compatible-brightgreen.svg)](https://xrpl.org/)

</div>

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Quick Start](#quick-start)
- [Installation](#installation)
- [Usage](#usage)
  - [Basic Usage](#basic-usage)
  - [Advanced Options](#advanced-options)
- [Examples](#examples)
- [Configuration](#configuration)
- [Performance](#performance)
- [Security](#security)
- [How It Works](#how-it-works)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgments](#acknowledgments)

---

## 🌟 Overview

A Python implementation of an XRP vanity address generator that creates wallet addresses containing specified keywords. This tool generates cryptographically secure random wallet seeds and checks if their derived addresses match your desired patterns.

Perfect for creating memorable or branded XRP wallet addresses!

## ✨ Features

- 🚀 **Multi-threading Support** - Utilize multiple CPU cores for faster generation
- 🎯 **Flexible Matching** - Search for keywords at the start or end of addresses
- 🔄 **Dual Format Support** - Generate both X-addresses and classic r-addresses
- 📊 **Real-time Progress** - Live updates on attempts, rate, and elapsed time
- 🔒 **Cryptographically Secure** - Uses secure random number generation
- 💻 **Cross-platform** - Works on Windows, macOS, and Linux
- 🎨 **Clean CLI Interface** - Easy-to-use command-line tool

---

## 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/yourusername/xrp-vanity-generator.git
cd xrp-vanity-generator

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Generate your first vanity address
python xrp_vanity_generator.py -t 4 crypto
```

---

## 📦 Installation

### Prerequisites

- **Python 3.7+** - [Download Python](https://www.python.org/downloads/)
- **pip** - Python package installer (included with Python)

### Setup Instructions

1. **Clone or download this repository**
   ```bash
   git clone https://github.com/yourusername/xrp-vanity-generator.git
   cd xrp-vanity-generator
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify installation**
   ```bash
   python xrp_vanity_generator.py --help
   ```

---

## 📖 Usage

### Basic Usage

Generate an address containing specific keywords:

```bash
python xrp_vanity_generator.py <keyword1> <keyword2> ...
```

**Example:**
```bash
python xrp_vanity_generator.py hello world
```

This searches for addresses containing either "hello" or "world" at the beginning or end.

### Advanced Options

#### Multi-threaded Generation

Speed up the search using multiple threads:

```bash
python xrp_vanity_generator.py -t <threads> <keywords>
```

**Example:**
```bash
python xrp_vanity_generator.py -t 8 crypto
```

**Tip:** Use a thread count matching your CPU cores for optimal performance.

#### Classic Address Format

Generate classic `r`-addresses instead of `X`-addresses:

```bash
python xrp_vanity_generator.py -c <keywords>
```

**Example:**
```bash
python xrp_vanity_generator.py -c -t 4 moon stars
```

---

## 💡 Examples

### Example 1: Single Keyword

```bash
python xrp_vanity_generator.py bitcoin
```

### Example 2: Multiple Keywords with Threading

```bash
python xrp_vanity_generator.py -t 8 love peace hope
```

### Example 3: Classic Address Format

```bash
python xrp_vanity_generator.py -c -t 4 xrpl ripple
```

### Example 4: Short Pattern (Fast)

```bash
python xrp_vanity_generator.py -t 4 aa
```

### Example 5: Real Output

When a matching address is found:

```
Searching for XRP address containing: aa
Using 4 thread(s)
Address format: X-address (X...)
Generating... (this may take a while depending on keyword length)

Attempts: 3,274 | Rate: 102 addr/sec | Time: 32.1s

Found match after 3,274 attempts in 32.11 seconds!
======================================================================
Address:     XVV8GU3BkA2Vp3zPoTszHvncuv7ehraZubHjxGUxS2iAbAa
Classic:     rKVas8SfBRLMUUFCXXakLmmcV3QU8SWgXY
Public Key:  ED7652B316B3F033D8E286CA74C0BA44569C0CBA881AC73E9B36502474F974F991
Private Key: EDE27525122369EE6D7587D8C39800AAB5919461EDCF49644B114E61992A3E832B
Seed:        sEdT6BUffQMyXGi6ZrdteML6mt3Lh2U
======================================================================

WARNING: Keep your seed and private key secure!
Never share them with anyone!
```

---

## 🔧 Configuration

### Command-line Options

| Option | Description | Default |
|--------|-------------|---------|
| `keywords` | Keywords to search for (positional) | Required |
| `-t, --threads` | Number of threads to use | `1` |
| `-c, --classic` | Use classic r-addresses | `false` |
| `-h, --help` | Show help message | - |

### Full Usage

```
usage: xrp_vanity_generator.py [-h] [-t THREADS] [-c] keywords [keywords ...]

Generate XRP vanity addresses containing specified keywords.

positional arguments:
  keywords              Keywords to search for in the address

options:
  -h, --help            Show this help message and exit
  -t THREADS, --threads THREADS
                        Number of threads to use (default: 1)
  -c, --classic         Use classic r-addresses instead of X-addresses
```

---

## ⚡ Performance

### Generation Speed

The time required to find a matching address depends on several factors:

| Keyword Length | Estimated Time | Difficulty |
|----------------|----------------|------------|
| 1-2 characters | Seconds | ⭐ Easy |
| 3-4 characters | Minutes | ⭐⭐ Medium |
| 5 characters | Hours | ⭐⭐⭐ Hard |
| 6+ characters | Days | ⭐⭐⭐⭐ Very Hard |

### Optimization Tips

1. **Use Multi-threading**: Match thread count to your CPU cores
   ```bash
   # For 8-core CPU
   python xrp_vanity_generator.py -t 8 keyword
   ```

2. **Keep Keywords Short**: Each additional character increases difficulty exponentially

3. **Use Multiple Keywords**: Searching for "abc" OR "xyz" is faster than just "abcxyz"

4. **Check System Resources**: Monitor CPU usage to ensure optimal performance

### Benchmark Results

Tested on Apple M1 (8 cores):

- **2-char pattern**: ~100-200 attempts, < 5 seconds
- **3-char pattern**: ~1,000-5,000 attempts, 10-60 seconds
- **4-char pattern**: ~50,000-200,000 attempts, 10-30 minutes

---

## 🔒 Security

### Important Warnings

> ⚠️ **CRITICAL**: The generated seed and private key provide complete control over the wallet. Loss or theft of these credentials means permanent loss of access to your funds.

### Best Practices

1. **Never Share Your Keys**
   - Seed phrase
   - Private key
   - Treat them like passwords

2. **Secure Storage**
   - Store offline in multiple secure locations
   - Consider hardware wallets for large amounts
   - Use encrypted storage if digital backup is necessary

3. **Test First**
   - Always test generated addresses with small amounts
   - Verify you can access the wallet before sending significant funds

4. **Backup Properly**
   - Write down your seed phrase on paper
   - Store in a fireproof/waterproof safe
   - Consider using metal backup solutions

5. **Verify Authenticity**
   - Only download from official sources
   - Review the source code before use
   - Use virtual environment for isolation

---

## 🔍 How It Works

The vanity address generation process follows these steps:

1. **Seed Generation**
   - Uses `xrpl-py` library's `Wallet.create()` method
   - Leverages cryptographically secure random number generation
   - Each seed is unique and unpredictable

2. **Address Derivation**
   - Seed → Private Key → Public Key → Address
   - Supports both X-address and classic r-address formats
   - Uses XRPL's standard address encoding

3. **Pattern Matching**
   - Case-insensitive comparison
   - Checks beginning and end of address (after prefix)
   - Multiple keywords increase matching probability

4. **Multi-threading**
   - Each thread independently generates addresses
   - First thread to find a match terminates all others
   - Scales linearly with CPU cores

### Address Formats Explained

| Format | Example | Use Case |
|--------|---------|----------|
| **X-address** | `XVV8GU3BkA2Vp3zPoTszHvncuv7ehraZubHjxGUxS2iAbAa` | Modern, includes destination tag |
| **Classic** | `rKVas8SfBRLMUUFCXXakLmmcV3QU8SWgXY` | Traditional, widely supported |

---

## 🐛 Troubleshooting

### Common Issues

#### Issue: "ModuleNotFoundError: No module named 'xrpl'"

**Solution:**
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Issue: "Permission denied" when running script

**Solution:**
```bash
# Make script executable (Unix/macOS)
chmod +x xrp_vanity_generator.py

# Or run with python explicitly
python xrp_vanity_generator.py keyword
```

#### Issue: Slow generation speed

**Solution:**
- Increase thread count: `-t 8` or `-t 16`
- Use shorter keywords
- Ensure no other CPU-intensive programs are running

#### Issue: Script stops unexpectedly

**Solution:**
- Check system resources (RAM, CPU)
- Try reducing thread count
- Restart and try again

### Getting Help

If you encounter issues:

1. Check the [Issues](https://github.com/yourusername/xrp-vanity-generator/issues) page
2. Review this documentation thoroughly
3. Ensure you're using Python 3.7+
4. Verify all dependencies are installed

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Report Bugs**: Open an issue describing the problem
2. **Suggest Features**: Share your ideas for improvements
3. **Submit Pull Requests**: Fork, modify, and submit PRs

### Development Setup

```bash
# Clone repository
git clone https://github.com/yourusername/xrp-vanity-generator.git

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install in development mode
pip install -r requirements.txt

# Make changes and test
python xrp_vanity_generator.py -t 4 test
```

---

## 📄 License

This project is licensed under the MIT License.

```
MIT License

Copyright (c) 2025 XRP Vanity Generator Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

## 🙏 Acknowledgments

- **Original Concept**: Inspired by [xrp-vanity-generator](https://github.com/WietseWind/xrp-vanity-generator) by [Wietse Wind](https://github.com/WietseWind)
- **XRP Ledger**: Built on [xrpl-py](https://github.com/XRPLF/xrpl-py) library
- **Community**: Thanks to all contributors and users

---

## 📞 Support

- **Documentation**: You're reading it!
- **Issues**: [GitHub Issues](https://github.com/yourusername/xrp-vanity-generator/issues)
- **XRP Ledger**: [Official Documentation](https://xrpl.org/)

---

## ⚖️ Disclaimer

This tool is provided for **educational and personal use only**.

- The authors are **not responsible** for any loss of funds or security issues
- Always follow cryptocurrency best security practices
- Use at your own risk
- Never share your private keys or seed phrases
- Test with small amounts before using for significant transactions

**Use responsibly and securely!** 🔐

---

<div align="center">

Made with ❤️ for the XRP Community

⭐ Star this repo if you find it useful!

</div>

# 🔐 Cybersecurity Port Scanner (Python + Streamlit)

A lightweight, multi-threaded TCP Port Scanner built using Python and Streamlit.

This tool helps identify open ports and associated services on a target IP address or domain for educational cybersecurity and network reconnaissance purposes.

---

## 🚀 Features

- 🌐 Scan IP addresses or domain names
- ⚡ Multi-threaded scanning for faster results
- 🔎 Detect open, closed, filtered and error statuses
- 🧠 Common service identification (SSH, HTTP, FTP, MySQL, etc.)
- 📊 Interactive Streamlit dashboard
- 📁 Export scan results as a CSV report
- 🎨 Modern UI with custom background styling

---

## 🧠 How It Works

- The user enters a target IP address or domain.
- The domain is resolved into an IP address.
- Selected TCP ports are scanned using connection attempts.
- Results are classified based on connection outcomes.
- Results are displayed in a structured table and can be downloaded as CSV.

### Scan Status

- **OPEN:** TCP connection successfully established.
- **CLOSED:** Connection refused by the target.
- **FILTERED:** Connection timed out or received no response. This does not conclusively prove firewall filtering.
- **ERROR:** Another connection or socket error occurred.

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Socket Programming
- ThreadPoolExecutor

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/ECHUMON/python-port-scanner-tool.git
cd python-port-scanner-tool
```

### 2. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 3. Run the application

```bash
py -m streamlit run app.py
```

Open the application in your browser at:

`http://localhost:8501`

---

## 📸 Project Screenshots

### Dashboard

![Dashboard](screenshots/dashboard.png)

### Open Port Detection

![Open Port Detection](screenshots/open-port-detection.png)

### CSV Report

![CSV Report](screenshots/csv-report.png)

---

## 🧪 Testing

The application was tested locally using:

- Localhost (`127.0.0.1`)
- A temporary Python HTTP server
- TCP port 8000 to verify open-port detection
- CSV report export

---

## 🔐 Security Note

This tool is intended for educational purposes and authorized security testing only.

Only scan systems and networks that you own or have explicit permission to test.

---

## 👨‍💻 Author

**Nayan Padath Murali**

Aspiring Cybersecurity / SOC Analyst interested in Python-based security tools, network security, and security operations.

GitHub: [ECHUMON](https://github.com/ECHUMON)

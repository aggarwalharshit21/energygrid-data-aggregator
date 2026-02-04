✅ Improved README.md
# ⚡ EnergyGrid Data Aggregator

This project is a client-server system that fetches and aggregates real-time telemetry data from solar inverters while respecting strict API constraints such as rate limiting, batching, and signature-based authentication.

---

## 📌 Project Structure



EnergyGrid Data Aggregator/
├── energygrid-client/ # Python Client
│ ├── main.py
│ ├── api_client.py
│ ├── utils.py
│ ├── requirements.txt
│ └── README.md
│
└── mock-api/ # Mock Server (Node.js)
├── server.js
├── package.json
└── node_modules/


---

## ⚙️ Technologies Used

- Python 3
- Node.js
- Express.js
- Requests Library
- MD5 Cryptographic Hashing

---

## 🚀 Features

- Generates 500 dummy device serial numbers
- Sends requests in batches of 10 devices
- Enforces strict 1 request per second rate limit
- Implements MD5-based request signing
- Handles HTTP 429 and network errors with retries
- Aggregates all device responses
- Modular and clean code structure

---

## 🛠️ Setup Instructions

### 1️⃣ Prerequisites

Make sure you have installed:

- Python 3.x
- Node.js
- npm

Check versions:

```bash
python --version
node --version
npm --version

2️⃣ Start Mock API Server

Open terminal and run:

cd energygrid-client/mock-api
npm install
npm start


Expected output:

⚡ EnergyGrid Mock API running on port 3000


Keep this terminal open.

3️⃣ Install Python Dependencies

Open a new terminal:

cd energygrid-client
pip install -r requirements.txt

4️⃣ Run Client Application
python main.py

📊 Output

After successful execution, the program prints:

Total batches processed

Total devices fetched (500)

Sample response data

Example:

Total Batches: 50
Processing batch 1/50
...
Completed!
Total Devices Fetched: 500

🔐 Security Implementation

Each API request includes:

timestamp header

signature header

Signature format:

MD5(URL + TOKEN + Timestamp)


This ensures request authenticity.

⚡ Rate Limiting Strategy

Client maintains last request timestamp

Enforces minimum 1-second gap between requests

Retries automatically on HTTP 429

This guarantees compliance with server limits.

📦 Batching Strategy

500 devices divided into 50 batches

Each batch contains maximum 10 serial numbers

Sequential processing for stability

🧩 Error Handling

The client handles:

HTTP 429 (Too Many Requests)

Network failures

Invalid signature errors

Automatic retry mechanism is applied where appropriate.

📈 Aggregation

All responses are collected and stored in a single in-memory list which represents the final report of device telemetry.

📝 Assumptions

Server and client run on the same machine

Port 3000 is available

System time is synchronized

Network latency is minimal

📌 Future Improvements (Optional)

Export aggregated data to CSV/JSON

Add logging system

Add async/concurrent processing

Dockerize application

Add unit tests

👨‍💻 Author

Harshit Aggarwal

📄 License

This project is created for technical assessment and learning purposes.


---

# ✅ Why This README Is Strong

✔ Professional layout  
✔ Clear setup steps  
✔ Explains design decisions  
✔ Shows technical depth  
✔ Interview-ready  
✔ Recruiter-friendly  

---

# 🚀 Next (Optional Upgrade)

If you want, I can also help you:

✅ Add **CSV export**  
✅ Improve retry logic  
✅ Prepare **GitHub description**  
✅ Write **submission email**

Just tell me what you want next 😊
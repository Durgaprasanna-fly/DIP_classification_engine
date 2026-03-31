Write-Host " Starting DLP System..."

# Step 1: Create virtual environment
if (!(Test-Path "venv")) {
    Write-Host " Creating virtual environment..."
    python -m venv venv
}

# Activate venv
Write-Host " Activating virtual environment..."
.\venv\Scripts\Activate

# Step 2: Install dependencies
Write-Host " Installing dependencies..."
pip install flask streamlit pandas scikit-learn joblib requests

# Step 3: Train model if not exists
if (!(Test-Path "dlp_model.pkl")) {
    Write-Host " Training ML model..."
    python train_model.py
} else {
    Write-Host " Model already exists"
}

# Step 4: Start Flask server
Write-Host " Starting Flask API..."
Start-Process powershell -ArgumentList "python app.py"

Start-Sleep -Seconds 3

# Step 5: Start Data Stream
Write-Host "📡 Starting Data Stream..."
Start-Process powershell -ArgumentList "python data_stream.py"

# Step 6: Start Streamlit Dashboard
Write-Host " Launching Dashboard..."
Start-Process powershell -ArgumentList "streamlit run dashboard.py"

Write-Host ""
Write-Host " All services started!"
Write-Host " Flask: http://127.0.0.1:5000"
Write-Host " Dashboard: http://localhost:8501"
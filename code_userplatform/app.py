import os
from flask import Flask, request, jsonify, render_template
import hashcat
import subprocess

app = Flask(__name__)

# Define paths
UPLOAD_DIR = './uploads'
CONVERTED_DIR = './converted'
WORDLIST_PATH = './wordlist/rockyou.txt' 

# Ensure directories exist
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(CONVERTED_DIR, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'message': 'No file part'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'message': 'No selected file'}), 400

    # Save the uploaded file locally
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    file.save(file_path)

    return jsonify({'message': 'File uploaded successfully!', 'filename': file.filename})

@app.route('/uploaded-files', methods=['GET'])
def get_uploaded_files():
    try:
        files = os.listdir(UPLOAD_DIR)
        return jsonify(files)
    except Exception as e:
        return jsonify({'message': f'Error retrieving files: {str(e)}'}), 500

@app.route('/convert/<filename>', methods=['POST'])
def convert_file(filename):
    file_path = os.path.join(UPLOAD_DIR, filename)
    converted_file_path = os.path.join(CONVERTED_DIR, filename.replace(".pcap", ".hc22000"))

    try:
        # Check if the file exists before conversion
        if not os.path.exists(file_path):
            return jsonify({'message': 'File not found for conversion.'}), 404

        # Convert PCAP to Hashcat format using hcxtools
        hcxtools_command = f'hcxpcapngtool -o {converted_file_path} {file_path}'
        subprocess.run(hcxtools_command, shell=True, check=True)

        # Run Hashcat on the converted file
        hashcat_command = f'hashcat --force -m 22000 {converted_file_path} {WORDLIST_PATH}'
        subprocess.run(hashcat_command, shell=True, check=True)

        return jsonify({'message': 'File converted and hashes processed successfully!', 'converted_filename': os.path.basename(converted_file_path)})

    except subprocess.CalledProcessError as e:
        return jsonify({'message': f'Error during conversion or hashcat execution: {str(e)}'}), 500

    except Exception as e:
        return jsonify({'message': f'An error occurred: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True)
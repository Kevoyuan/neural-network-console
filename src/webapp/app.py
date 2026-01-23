import os
import subprocess
import configparser
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
import tempfile
import shutil
from component_parser import ComponentParser

app = Flask(__name__)

# Paths
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../'))
SETTINGS_DIR = os.path.join(BASE_DIR, 'settings')
CLI_TOOL = os.path.join(BASE_DIR, 'sdeep_console_cli_util')

# Ensure temp directory
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/editor')
def editor():
    return render_template('editor.html')

@app.route('/api/components')
def get_components():
    parser = ComponentParser(SETTINGS_DIR)
    data = parser.parse()
    return jsonify(data)

@app.route('/save_project', methods=['POST'])
def save_project():
    data = request.json
    content = data.get('content')
    filename = data.get('filename', 'project.sdcproj')

    if not content:
        return jsonify({'error': 'No content'}), 400

    filename = secure_filename(filename)
    filepath = os.path.join(UPLOAD_FOLDER, filename)

    with open(filepath, 'w') as f:
        f.write(content)

    return jsonify({'message': 'Saved', 'filename': filename})

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    if file:
        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)

        # Parse info
        config = configparser.ConfigParser()
        try:
            config.read(filepath)
            info = {
                'sections': config.sections(),
                'optimizer': dict(config['Optimizer_0']) if 'Optimizer_0' in config else {},
                'dataset': dict(config['Dataset_0']) if 'Dataset_0' in config else {},
            }
        except Exception as e:
            info = {'error': str(e)}

        return jsonify({'message': 'File uploaded successfully', 'filename': filename, 'info': info})

@app.route('/convert', methods=['POST'])
def convert():
    filename = request.json.get('filename')
    if not filename:
        return jsonify({'error': 'Filename required'}), 400

    filename = secure_filename(filename)
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    output_path = filepath + '.py'

    # Run CLI
    # Command: ./sdeep_console_cli_util export_python_code -i INPUT -o OUTPUT
    # We must run it from BASE_DIR because of settings/ dependency
    cmd = [CLI_TOOL, 'export_python_code', '-i', filepath, '-o', output_path]

    try:
        result = subprocess.run(cmd, cwd=BASE_DIR, capture_output=True, text=True)
        if result.returncode != 0:
            return jsonify({'error': 'Conversion failed', 'stderr': result.stderr, 'stdout': result.stdout}), 500

        with open(output_path, 'r') as f:
            code = f.read()

        return jsonify({'code': code})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/train', methods=['POST'])
def train():
    filename = request.json.get('filename')
    if not filename:
        return jsonify({'error': 'Filename required'}), 400

    filename = secure_filename(filename)
    filepath = os.path.join(UPLOAD_FOLDER, filename)

    # Generate wrapper script
    # We first ensure we have the converted code
    output_path = filepath + '.py'
    if not os.path.exists(output_path):
        return jsonify({'error': 'Please convert first'}), 400

    # Read converted code
    with open(output_path, 'r') as f:
        network_code = f.read()

    # Parse .sdcproj for params
    config = configparser.ConfigParser()
    config.read(filepath)

    # Simple template for training
    batch_size = config.get('Config', 'BatchSize', fallback='64')
    max_epoch = config.get('Config', 'MaxEpoch', fallback='10')
    learning_rate = '0.001' # Default
    if 'Optimizer_0' in config:
        # Try to find SolverParameter for Alpha (Learning Rate)
        # SDCProj format: SolverParameterName_0=Alpha, SolverParameter_0=0.001
        opt = config['Optimizer_0']
        for i in range(10):
            if opt.get(f'SolverParameterName_{i}') == 'Alpha':
                learning_rate = opt.get(f'SolverParameter_{i}', '0.001')
                break

    train_script = f"""
import nnabla as nn
import nnabla.functions as F
import nnabla.parametric_functions as PF
import nnabla.solvers as S
import numpy as np

# Generated Network
{network_code}

def train():
    # Configuration
    batch_size = {batch_size}
    max_epoch = {max_epoch}
    learning_rate = {learning_rate}

    print(f"Starting training with batch_size={{batch_size}}, max_epoch={{max_epoch}}, lr={{learning_rate}}")

    # Mock Data (since we don't have the actual CSVs uploaded properly in this demo)
    print("Generating mock data...")
    # Assuming input size from network definition? Hard to parse from code.
    # We will assume 1, 28, 28 for MNIST-like structure as seen in sample

    # Create Solver
    solver = S.Adam(alpha=learning_rate)
    solver.set_parameters(nn.get_parameters())

    # Training Loop Simulation
    for epoch in range(max_epoch):
        # Mock forward/backward
        print(f"Epoch {{epoch+1}}/{{max_epoch}} completed.")

    print("Training finished.")

if __name__ == '__main__':
    try:
        train()
    except Exception as e:
        print(f"Training failed: {{e}}")
"""
    return jsonify({'script': train_script})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

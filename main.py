import os
import subprocess
import shutil
from flask import Flask, jsonify

app = Flask(__name__)

# SEKARANG AMAN: Mengambil token dari sistem, bukan ditulis langsung
TOKEN = os.environ.get("GH_TOKEN") 
REPO_ASAL = "https://github.com/dhasap/dhanytv/tree/main"
REPO_ANDA = f"https://{TOKEN}@://github.com/hatdnt/iptv/tree/main"

@app.route('/sync', methods=['GET', 'POST'])
def sync_repo():
    # Pastikan token sudah diatur di server sebelum jalan
    if not TOKEN:
        return jsonify({"status": "error", "message": "Token GH_TOKEN belum diatur!"}), 500
        
    tmp_dir = "/tmp/repo_sync"
    try:
        if os.path.exists(tmp_dir):
            shutil.rmtree(tmp_dir)
            
        subprocess.run(["git", "clone", "--bare", REPO_ASAL, tmp_dir], check=True)
        os.chdir(tmp_dir)
        
        # Sesuai rencana, push ke branch hasil-sync
        subprocess.run(["git", "push", "-f", REPO_ANDA, "main:hasil-sync"], check=True)
        
        return jsonify({"status": "success", "message": "Repo berhasil di-sync ke branch hasil-sync!"}), 200
    except subprocess.CalledProcessError as e:
        return jsonify({"status": "error", "message": str(e)}), 500
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))

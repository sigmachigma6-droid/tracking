from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

@app.route('/')
def index():
    if request.headers.getlist("X-Forwarded-For"):
        user_ip = request.headers.getlist("X-Forwarded-For")[0]
    else:
        user_ip = request.remote_addr

    print("\n" + "="*50)
    print(f"🚨 [ALERT] NEW PLAYER CONNECTED!")
    print(f"🌐 IP Address: {user_ip}")
    print("="*50)

    if user_ip not in ['127.0.0.1', '::1']:
        try:
            geo = requests.get(f"https://ipapi.co/{user_ip}/json/", timeout=5).json()
            print(f"📍 [IP GEO] Country: {geo.get('country_name')} | Region: {geo.get('region')} | City: {geo.get('city')}")
            print(f"🏢 [PROVIDER] ISP/Network: {geo.get('org')}")
            print("-"*50)
        except Exception as e:
            print(f"❌ Could not fetch IP lookup data: {e}")
            
    return render_template('index.html')

@app.route('/save-location', methods=['POST'])
def save_location():
    data = request.get_json()
    
    print("\n🎯 [INCOMING GPS HANDSHAKE DATA]")
    
    if 'error' in data:
        print("⚠️ [STATUS] User bypassed or denied location permission dialog.")
        print("-" * 50 + "\n")
        return jsonify({"status": "acknowledged", "code": 301})
        
    lat = data.get('latitude')
    lng = data.get('longitude')
    acc = data.get('accuracy')
    
    print(f"🛰️ Exact Latitude  : {lat}")
    print(f"🛰️ Exact Longitude : {lng}")
    print(f"📐 Signal Accuracy : {acc} meters")
    print(f"🗺️ GOOGLE MAPS LINK: https://www.google.com/maps?q={lat},{lng}")
    print("-" * 50 + "\n")
    
    return jsonify({"status": "verified", "code": 200})

if __name__ == '__main__':
    app.run(debug=True, port=5000)

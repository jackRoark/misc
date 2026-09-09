import functions_framework
import requests

@functions_framework.http
def check_originating_ip(request):
    try:
        # Query an external service to fetch the current outbound IP
        response = requests.get('https://api.ipify.org?format=json', timeout=5)
        ip_data = response.json()
        originating_ip = ip_data.get('ip')
        
        # Log the IP address to Cloud Logging
        print(f"Outbound API calls are currently originating from: {originating_ip}")
        
        return f"Originating IP: {originating_ip}", 200
        
    except requests.RequestException as e:
        print(f"Error determining originating IP: {e}")
        return "Failed to determine IP", 500

print(check_originating_ip)
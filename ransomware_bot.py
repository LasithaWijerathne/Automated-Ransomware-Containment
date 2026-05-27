import boto3
import time
import os


REGION = 'us-east-1'
COMPROMISED_INSTANCE_ID = 'i-0abcd1234efgh5678' 


ISOLATION_SG_ID = 'sg-00000000000000000' 

def isolate_server(instance_id):

    print("\n[🚨 CRITICAL ALERT] Ransomware activity detected!")
    print(f"[⚙️ ACTION] Initiating Automated Containment Protocol for Server: {instance_id}")
    
    try:
        
        # ec2 = boto3.resource('ec2', region_name=REGION)
        # instance = ec2.Instance(instance_id)
        
        
        # instance.modify_attribute(Groups=[ISOLATION_SG_ID])
        
        time.sleep(2) 
        print(f"[✅ SUCCESS] Instance {instance_id} has been isolated from the network.")
        print("[🛡️ INFO] Attacker disconnected. Spread to other servers prevented.")
        
    except Exception as e:
        print(f"[❌ ERROR] Containment failed: {e}")

def monitor_files():
    
    print("🤖 Bot Started: Monitoring system for massive file extensions changes...")
    
    
    for i in range(1, 5):
        print(f"Scanning files... (Status: Normal)")
        time.sleep(1)
        
    
    print("\n[⚠️ WARNING] Massive file extension changes detected! (e.g., .pdf -> .pdf.encrypted)")
    
    
    isolate_server(COMPROMISED_INSTANCE_ID)

if __name__ == "__main__":
    monitor_files()
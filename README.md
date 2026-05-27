# Automated Ransomware Containment Bot (AWS Incident Response)

An automated incident response script built with Python and AWS Boto3 to detect and mitigate ransomware attacks in cloud environments.

## 🛡️ Core Features
* **Automated Threat Detection:** Monitors for massive file extension changes (e.g., `.encrypted`) indicative of ransomware activity.
* **Rapid Containment (Network Isolation):** Uses AWS EC2 APIs to instantly modify Security Groups, isolating the compromised server from the network.
* **Spread Prevention:** Cuts off attacker access and prevents the malware from moving laterally to other critical infrastructure.

## 💻 Technologies Used
* **Language:** Python
* **Cloud API:** AWS Boto3
* **Concepts:** Cloud Security, Incident Response, Network Isolation

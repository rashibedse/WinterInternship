bastion based access has been set
no public ip can acces private instances
Step 1: IAM Permissions
Attached the CloudWatchAgentServerPolicy to the EC2 IAM Role.

This granted the instances permission to write custom metric data to CloudWatch.

Step 2: Manual Agent Installation (Ubuntu/Debian)
Since the instances were in a private subnet with restricted SSM access, I manually installed the CloudWatch Agent via the terminal.

Command used: wget to fetch the .deb package followed by sudo dpkg -i to install.

Step 3: Custom JSON Configuration
Created a config.json file to tell the agent specifically to track disk_used_percent on the root (/) partition.

Configuration Logic:

JSON

"disk": {
  "measurement": ["used_percent"],
  "resources": ["/"]
}
Step 4: Service Initialization
Started the agent using the amazon-cloudwatch-agent-ctl utility.

Verified the service was active (running) via systemctl.

Step 5: CloudWatch Alarm Creation
Once the CWAgent namespace appeared in the CloudWatch console, I selected the disk_used_percent metric.

Threshold: Set a static alarm to trigger when disk usage exceeds 80%.
![cpu and disk alarms](image-36.png)
![created second version of launch template for ec2 detailed monitoring](image-37.png)
![ddata points are so frequest the raph is jagged rather than having flat lines: proof that detailed monitoring(1 minute intervals in active)](image-38.png)
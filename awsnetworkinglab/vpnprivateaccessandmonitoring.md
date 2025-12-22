Task 6: VPN, Private Access and MOnitoring 
The objective was the ecure private access and enable monitoring. The first lab was the set up a Bastion Baed access or AWS Client VPN: We did create a Bastion Host in a public subnet and then restricted SSH access to the bastion ec2 instance from my ip and the aapp servers with the Bastion EC2 instance. So the AWS Client VPN wasnt required here. We have also ensured no public IP can access private instances earlier in the tasks as the access on the App Server was confirmed to work via Bastion only. Next was configuring CloudWatch CPU and Disk alarms. We created 
We created a CloudWatch CPU alarm by going to EC2 and getting the metric CPUUtilization and setting the condition static -> greater than 70 for 5 minutes. And set the alarm name to cpuutilexceeded. Now CPU utilization is a hypervisor level metric- aws can see how much power the physical hardware is giving to the VM from the outside without ever looking into the machine- thus it can track this by default. But with disk usage: it is an os level metric. For privacy and security: AWS cannot see inside the Ubuntu File System to know the what is exactly stored within the disks created. To get this informtation: we have to install the cloud watch agent inside the operating system which acts like a spy collecting data from the inside and pushing it out to the cloud watch dashboard. For this first of all we configure the permissions of the EC2-S3Read-Only role which has access to the Bastion and App Server instance and add a policy of CloudWatchAgentServerPolicy= which grants instances permission to write metrics to CloudWatch. Then we installed cloud watch agent on the private app server with wget and then used dpkg to open and save it as snap and apt both didnt work. Then a specific config file was created
![the config file](image-41.png)
Then we restarted the amazon cloudwatch agent process adn voila- we go to CloudWatch and select select metric so a new label called CWAgent appears which contains the disk_used_percent metric and we slect that and create the alarm.
![cpu alarm created](image-31.png)
![cpu and disk alarms](image-36.png)

Next is to enable ALB access logs to s3. For this we create a new S3 buckets for ALB logs and then go to projectALB and attributes and there we enable the ALB access logs and route it to the s3 bucket. For this a new policy had to be written to the bucket so it would be accessible and editable: 
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::127311923021:root"
            },
            "Action": "s3:PutObject",
            "Resource": "arn:aws:s3:::projectalbaccesslogs7026/AWSLogs/240191057026/*"
        }
]
}
![elb logs in s3 bucket](image-42.png)
Lastly we enavled EC2 detailed monitoring: which was earlier mentioned: we go to ec2 > launch templates > action > modify template create new version
![created second version of launch template for ec2 detailed monitoring](image-37.png)
So now if we go check in cloud watch: we can see proper metrics
![boom](image-43.png)
This is in UTC Time Zone. 

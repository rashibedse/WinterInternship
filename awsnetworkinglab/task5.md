Task 5: Load Balancer + Auto Scaling
Our objective was to build a highly available application layer which was implemented through the application load balancer. We firsst developed a standardized launch template: projectLTAppServer to ensure the consistent deployment of all App Server Instance. Going forward we also enable cloud watch detailed monitoring in launch templates. 
This is the script put in user data to be enabled on startup
#!/bin/bash
export DEBIAN_FRONTEND=noninteractive
apt-get update -y
apt-get install -y apache2
systemctl start apache2
systemctl enable apache2
echo "I am instance: $(hostname)" > /var/www/html/index.html
![made a launch template](image-26.png)
Then we created a target group with 0 initial instances to allowe the ASG to manage registration dynamically. We deployed projectALB withing an ALBSG- which allows inbound HTTP traffic and HTTPS traffic. Then we went to our App Security Group and allowed Inbound access fromt he ALB SG: this ensures that the application servers are shielded from direct public internet access. The path for health checks is kept /.
![Target Group created with 0 registered instances because ASGs do that or us later](image-27.png)
![Created projectALB with new security group ALBSG which allows inbound http and https traffic](image-28.png)
![updated inbound rules for projectSG-App](image-29.png)
We create the Auto Scaling group with selecting our lauch template, selecting the private subnets who are the actual works, attach it to an existing balanccer: projectALB.... Keep the group size: desired 2, minimum 2 max 4 nad enable ELB Health checks. 
![asgcreated](image-30.png)
We have oour ALB DNS so we copy and paste it . 
![alb dns](image-33.png)
After refreshing couple of time: traffic hits 10.0.11.184 and 10.0.12.23 regularly: proving that the ALB successfully routes requests across the multiple AZs.
![refreshed alb dns fives times](image-34.png)
After deleting the 10.0.12.23 instance from the EC2 Dashboard: after waiting for a while and then refreshing the alb dns again: a new ec2 instance has been formed which can be confirmed again from the ec2 dashboard after refreshing that. 
![after deleting 10.0.12.23 intance- new automatically created](image-35.png)

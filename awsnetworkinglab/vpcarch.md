Phase 1: AWS Networking Foundation: VPC advanced 

We start with designing a scalable VPC architecture with public and private subnets ensuring controlled internet access and flow logs- which were completely new to me.
Created a custom VPC because it gives us more control over IP addressing, routing and security than what a default VPC would provide us. We create one called projectVPC with IPv4 CIDR 10.0.0.0/16. 
![Created VPC](image.png)
We create 2 public subnets, 2 private subnets. 
![subnets created](image-2.png)
A new internet gateway was created for the public subnets to connect to the internet: projectIGW and also a NAT Gateway so our private subnets can indirectly access the internet while still blocking inbound access(projectNATGW).
![projectNATGW](image-1.png)
We create publicprojectRT for our public subnets which routes to projectIGW so our public subnets can access the Internet and privaateprojectRT associated with the private subents routing to projectNATGW. 
![Public Route Table](image-3.png)
![Private Route Table](image-4.png)
Lastly we enable VPC Flow Logs. Flow Logs capture network traffic meta data whose destination is CloudWatch Logs and we create a special IAM role for flow logs. So this VPCFlowLogs IAM role is actually assumed by the AWS VPC flow logs service whose sole purpose is to write cloud watch logs. 
![Flow Logs](image-5.png)
We verify that these flow logs are working by looking at the rapidly generated logs in CloudWatch > Logs > Live Tail. Even though the EC2 instance is not running at this point: AWS itself is performing a ton of functions in relations to the VPC like autiomated health checks, the console itself generating traffic and the NAT gateway sending keep-alive traffic. All our received on port 443 which signals that it is just normal HTTPS internet traffic. 
![Live Tail](image-6.png)
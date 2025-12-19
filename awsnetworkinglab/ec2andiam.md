Task 2: EC2+ IAM + Security Hardening
We first created and IAM role for allowing EC2 instances to access Amazong S3 without storing access keys on the instance- so we attach the policy: AmazonS3ReadOnlyAccess and name it EC2-S3-ReadOnly. This eliminates the need for static credentials on EC2 instances. 
![EC2-S3-Only](image-7.png)
Then i have created 2 separate security grousp: projectSG-App(inbound only from the bastion security group and out bound all traffic allowed)and projectSG-Bastion(in bound SSH allowed only from admins public IP an doutbound all  traffic allowed)
![security groups created](image-8.png)
We launch Bastion Host with stated in Public Subnet A with an Elastic IP and IAM role EC2-S3-ReadOnly and security group: projectSG-Bastion. and we launch teh App Server with respective configurations. The App Server is on private subnet A
![ssh into bastion from local machine and copy key file into bastion](image-9.png)
Then we access the app server from the Debian Ubuntu Vm: Local Machine -> Bastion Host (Public)-> App Server(Private)
![sshed into app server (private) from bastion](image-10.png)
An attempt was made to SSH directly into the App Server from the local machine- for which we get that the connection is refused on port 22: so security groups are correctly blocking direct access.
and ofc ![if we try to ssh into app server from local machine then then connection is refused on port 22](image-11.png)
Lastly we implemented Linux Security Hardening by updating /etc/ssh/sshd_config for both instanced by setting:
PermitRootLogin no
PasswordAuthentication no
then we systemctl restart ssh
Fail2Ban was installed and enavled to protect against brute-force attacks: to be notified if someone tries to guess our SSH key a couple times. 
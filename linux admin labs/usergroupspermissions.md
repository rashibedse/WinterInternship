Task 2: User, Groups and advanced permissions
Learn user management and permission handling.

Create two users: dev1 and dev2.

Create a group named developers and add both users to it.

Create a project directory at /projects/app.

Assign group ownership and enable the setgid bit to ensure group inheritance.

Verify that new files inherit the correct group permissions.

a. and b. Lets first create the 2 users dev1 and dev2. for that lets create the group and add the users in it. 
![alt text](image-3.png) - both users have been added with commands: 

sudo groupadd devs
sudo useradd -g developers dev1
sudo useradd -g developers dev2

c. Creating a project directory at /projects/app- for which we use sudo mkdir -p /projects/app - to make it at root. 

d. Next we assign group ownership using chown and then enable the setgid bit for ensuring group inheritance

We did that 1. sudo chown :developers projects/app
and then to set the setgid bit: sudo chmod g+s projects/app. So g represents the users in the group and + causes the selected file mode bits to be addes to the file mode bits of each file. Then we use s: to set user and group ID on execution. 
![alt text](image-4.png)

e. So if we create a new file in projects/app 
![alt text](image-5.png)

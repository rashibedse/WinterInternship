Task 3: Package Management & Services

Work with software installation and service management.

Install the Nginx web server using the package manager.

Start, stop, and restart the service using systemctl.

Enable the service to start automatically at system boot.

Modify the default listening port (e.g., change to port 8080).

Validate the configuration and confirm the service is running correctly.

First we install Nginx web server using APT: so sudo apt install nginx. Before that I used sudo apt search nginx to find out what exactly should I install. 
After I start: sudo systemctl start nginx: 
![alt text](image-6.png)

Here are all the commands to start stop restart the nginx server: 
![alt text](image-7.png)

Now to enable the service to start automatically at system boot: we use suo systemctl enable ngnix. And just to check I turned the VM off and turned it on again- and then ran the command sudo systemctl list-unit-files --type=service and sure enough, nginx is enabled. 

Changing the listening port from the default (80) to 8080 is was not readily available but: I can be done by editing the the default file- which consists of the default Nginx configuration. The path to that file is etc/nginx/sites-enabled/default. 

There is server: we can just replace 80 with 8080
![alt text](image-8.png)

And the check if the service is running on port 8080: we try it on the browser: 
![alt text](image-9.png)

And then I sudo systemctl disable nginx and changed the default port back to 80.
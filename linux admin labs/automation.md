Task 7: Automation & Final Project

Apply automation and deploy a simple service.

Create a system_health.sh script to monitor disk usage, memory, and CPU.

Configure alerts for high disk usage.

Schedule the script using cron for automated execution.

Deploy a basic Nginx website with secure file and directory permissions

I created an extremely simple system_health.sh script which is given as follows: 

diskthreshold=90

echo "System Health Check: $(date)"

echo "DISK REPORT"
df -h

usage=$(df -P | awk 'NR ==2 {print $5}' | sed 's/%//')

if [ "$usage" -ge "$diskthreshold" ]; then
        echo "disk aler disk alert"
else
        echo "disk ok"
fi

echo "CPU AND MEMORY REPORT"
vmstat

So the parameter of high disk usage is the the percentage of dusk being used- which in df -h is the 2nd value in the 5th column: which we grab using awk and remove the % sign from it using sed. If the value is within threshold aka less than 90: we echo disk ok every time. or we check if the usage is greater than equal to the threshold provided and print an alert message out. vmstat conveniently prints out user friendly CPU and Memory information. 
So the crontab I created was to run this script every minute and save it in a file named log.txt so we can see this run. And I used crontab-generator.org to set the command properly. 
* * * * * /home/kali/Desktop/system_health.sh >> /home/kali/Desktop/log.txt

and I have kept this running for about 5 minutes now so log.txt should be pretty full: 
![alt text](image-20.png)

So there's that- all messages are disk ok. Let's cleanup and go ahead with the last task: Deploy a basic Nginx website with secure file and directory permissions

For this task, I deployed a basic Nginx website on a Linux system with proper file and directory permissions. Instead of hosting the default Nginx page, I created a simple custom website to better understand how real websites are structured and served.

The website displays an image of a scenery, some text, and a button to purchase the scenery. Since a scenery cannot actually be purchased, clicking the button triggers a JavaScript function that prints an error message on the page. This allowed me to work with HTML, CSS, JavaScript, and static assets together rather than just a single HTML file.

All website files were placed inside /var/www/rashi-site/html. This directory contained index.html, index.css, errorrender.js, and an image file (Untitled.jpeg). The index.html file links the CSS and JavaScript files directly and displays the image, text, and button. When the button is clicked, a JavaScript function updates the page with an error message saying that something went wrong.

index.html:
![alt text](image-25.png)

index.css
![alt text](image-21.png)

and errorrender.js
let errorParagraph= document.getElementById("error")
console.log(errorParagraph)

function purchase()
{
    console.log("button clicked")
    errorParagraph.textContent= "Something went wrong, please try again later. "
}
Then over here I configured the roles properly: 
sudo chown -R root:www-data /var/www/rashi-site
sudo chmod -R 750 /var/www/rashi-site
sudo chmod -R 640 /var/www/rashi-site/html/*

To follow proper security practices, I configured file ownership and permissions carefully. I set the owner of the entire /var/www/rashi-site directory to root and the group to www-data, since Nginx runs as the www-data user. This ensures that only the root user can modify the files, while Nginx is allowed to read them in order to serve the website.

I applied permissions recursively using chmod. The /var/www/rashi-site directory was given 750 permissions, meaning the owner has read, write, and execute access, the group has read and execute access, and others have no access. This allows Nginx to traverse the directory but prevents unauthorized users from accessing it. The files inside the html directory were given 640 permissions, meaning the owner can read and write, the group can read only, and others have no access. This ensures that Nginx can read the website files but cannot modify them.

After setting up the files and permissions, I created a custom Nginx server configuration in /etc/nginx/sites-available/rashi-site. The configuration listens on port 80, uses localhost as the server name, and points the root directory to /var/www/rashi-site/html with index.html as the default file. I enabled this configuration by creating a symbolic link in the sites-enabled directory and removed the default Nginx site to avoid conflicts.
server {
        listen 80;
        server_name localhost;
        root /var/www/rashi-site/html;
        index index.html;
}

I then stopped and disabled Apache2 so that it would not interfere with Nginx on port 80. After enabling and starting Nginx, I verified the configuration using nginx -t to ensure there were no syntax errors. Initially, the Apache default page still appeared in a normal browser window, but the Nginx site loaded correctly in incognito mode. This indicated that the issue was caused by browser caching rather than a server misconfiguration.

![alt text](image-23.png)

To resolve this, I performed a hard refresh using Ctrl + Shift + R, which cleared the cached content. After doing this, the custom Nginx website loaded correctly in the normal browser as well. At this point, the site was successfully deployed with correct ownership, secure permissions, and a working Nginx configuration
![alt text](image-24.png)

And thus the nginx website has been deployed. 

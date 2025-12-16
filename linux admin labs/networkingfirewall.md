Task 5: 
know how your machine talks to the world.

Check IP, gateway, DNS

Test internet using ping and curl

See which ports are listening

Configure firewall rules (allow/deny ports)

Verify rules actually work

![alt text](image-13.png)
We identify out default gateway as 10.0.2.2, accessing the resolving confgiuration file to get our dns server 10.0.2.3 and my ip address 10.0.2.15. 
![alt text](image-14.png) 
Testing internet using ping and curl: 

by running netstat -tulnp we get tcp and tcp6 listening ports open. 

for configuring our firewall rules: we are gonna use iptables: In the input table we add 2 rules: 

sudo iptables -A INPUT -p tcp --dport 4444 -j DROP
sudo iptables -A INPUT -p tcp --dport 80 -j ACCEPT

and to see if it is working: we do curl http://localhost:80/
In this I had to make sure nginx process was started with systemctl. But after i did that: it worked.
 ![alt text](image-15.png)

 

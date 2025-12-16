Task 4: Disk Management & Mounts

Understand storage devices and persistent mounts.

Identify available disks and partitions.

Create a mount point at /mnt/data.

Mount a filesystem or loop device to the directory.

Configure persistent mounting using /etc/fstab.

Verify the mount remains active after a system reboot.

Since this topic new for me, I will explain what I understand as I go through each subtask. 
So mounting disks and partitions in linux attaches additional storage devices to the already active filesystem so applications and users access data through regular directories instead of the raw devices as storage devices are just files until you attach them somewhere- that somewhere where you mount said storafe is called a mount point. 
First we are gonna identify the disks and patterns: which includes:
* what disks exist
* what partitions exist
and
* what filesystem we are using

For this we use the command: lsblk: list block devices
which gives us: 
![alt text](image-10.png)
In sda: sd stands for SCSI disk and a is the first disk. SD covres all disks like SATA, USB, SSDs, etc. and sda1, sda2 and sda5 are the first, second and 5th paritions.given with them are their size: so 20GB is the spaced allocated to the VM. sda1 is 18.96GB: where almost are entire disk lives and is mounted on / (root). sda5 is of 1.1GB and is used when the real RAM is full: although the system will work extremely slow. And sr0 stands for CD/DVD drives- which isnt significant because it is on a virtual machine. 

Everything in linux is a file or a folder- so creating a mount point is basically just an empty folder. There is a convention for manual mounts: mnt

So we create a mount point with: sudo mkdir -p /mnt/data. 
Let's mount a filesystem onto here- aka create a partition:
with sudo mount /dev/sdb1 /mnt/data : so mount storage /dev/sdb1 into access point /mnt/data. Which is not possible since I dont have sdb virtual disk- at all. Thus we will mount a loop device instead of a filesystem. 
We create a fake disk file:
sudo dd if = /dev/zero of= /root/data.img bs =1M count=500. 

so create a fake disk file and save it to root/data.img whose size is 500MB
![alt text](image-11.png)

Now we have a fake disk: we mount it like we would mount a normal disk: 
first we put a filesystem on to it: sudo mkfs.ext4 /root/data.img
and then we mount it using loop
sudo mount -o loop /root/data.img /mnt/data

so now if we check using df -h: Linux has created a loop device /dev/loop0

We can add files and directories in here- it would work like a proper filesystem now. 

Next is to configure persistent mounting using /etc/fstab. Why do you need persistence? Since manual mounts disappear after reboot but servers cannot forget the disks- we need to mount something onto the disks everytime the system boots automatically to ensure it's existence. For this we use /etc/fstab- each line is basically the rule system of each file system
![alt text](image-12.png)

Added the line /root/data.img  /mnt/data  ext4  loop  0  0- the details of the filesystem and saved. and then we sudo mount -a which mounts all file systems mentioned in /etc/fstab. 
After rebooting and lsblk: we still have /mnt/data in there- which is perfect. Infact I added a testfile in the disk earlier so- which is still there in the disk so that's perfect. 

That's it for now. 
Task 1: System Basics & File Operations
Understand basic system information and file handling.

Identify the operating system version, kernel version, and hostname.

Create a directory structure at /lab/day1/files.

Generate five files containing random data.

Determine the largest file and the most recently modified file.

Archive and compress the directory for backup or transfer.
day1

a. Identify the operating system version, kernel version, and hostname.
For identifying system information: we use the command uname. So with flag: uname -a: prints all the details of the system. 
We get: OS Name: Linux 
        Kernel Version: #1 SMP PREEMPT DYNAMIC Debian 6.12.57-1 (2025-11-05)
        hostname: rara
Using man uname: uname -s gives kernel name, uname -v gives kernel version and hostname: gives the name of the system's host

b. Creating a directory structure at /lab/day1/files
![alt text](image.png)
Although we could normally create directories one at a time using mkdir- I used -p to create all the directories, including the nested ones at once. -p stands for parents. 
Thus: mkdir -p /lab/day1/files

c. Generate five files containing random data.
Either we can do it normally: so echo "random text" > file1, times 5. 
There is also a cheeky little command I used: called tee with the flag -a which would append to the files mentioned/ created. 
echo "sdgbfldhbvlBDGV" | tee -a f1 f2 f3 f4 f5

After modifying contents: we can use ls -S to sort the files by size and ls -t to sort the files by last modified time. 
![alt text](image-1.png)


e. Archive and compress the directory for backup or transfer.
To make an archive file we use the tar command. 
tar cf files.tar files -> files.tar : an archived zip file
but for a compressed file: we use: tar czf files.tar.gz files
And we can clearly see the difference in the sizes: 
![alt text](image-2.png)

We used the options c for creating the archive, f for specifying the file and z for writing compressed archives in the gzip format. 
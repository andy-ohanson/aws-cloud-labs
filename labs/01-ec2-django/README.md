# Lab 1 — Django on Amazon EC2

I deployed a course-provided Django movie application on an Ubuntu EC2 instance. I checked the home page locally, then opened it through the instance’s Elastic IP on port 8000.

The screenshots follow the original coursework order. Dark masks cover identifying details.

## Instance and Elastic IP

![The selected t3.micro instance was running with all three status checks passed.](evidence/lab1-01.png)

*1. The selected `t3.micro` instance was running with all three status checks passed.*

![The Elastic IP details showed the public address associated with that instance.](evidence/lab1-02.png)

*2. The Elastic IP details showed the public address associated with that instance.*


## Remote access and setup

![I connected to Ubuntu over SSH using VS Code.](evidence/lab1-03.png)

*3. I connected to Ubuntu over SSH using VS Code.*

![I cloned the course repository on the remote instance.](evidence/lab1-04.png)

*4. I cloned the course repository on the remote instance.*

![I installed the dependencies and ran the database migrations. The movie migration completed with a time zone warning.](evidence/lab1-05.png)

*5. I installed the dependencies and ran the database migrations. The movie migration completed with a time zone warning.*

![Django 4.1 started its development server on port 8000. Its system check reported no issues.](evidence/lab1-06.png)

*6. Django 4.1 started its development server on port 8000. Its system check reported no issues.*

![The Movies page loaded at localhost:8000. The server logged an HTTP 200 response.](evidence/lab1-07.png)

*7. The Movies page loaded at `localhost:8000`. The server logged an HTTP 200 response.*


## Browser access

![The inbound rule editor showed HTTP, SSH, HTTPS and TCP port 8000 open to all IPv4 sources.](evidence/lab1-08.png)

*8. The inbound rule editor showed HTTP, SSH, HTTPS and TCP port 8000 open to all IPv4 sources.*

![The EC2 console confirmed the security group update.](evidence/lab1-09.png)

*9. The EC2 console confirmed the security group update.*

![The Movies page loaded through the Elastic IP on port 8000.](evidence/lab1-10.png)

*10. The Movies page loaded through the Elastic IP on port 8000.*

![The Django admin login form opened. ](evidence/lab1-11.png)

*11. The Django admin login form opened.*


The lab used a development server and broad inbound access. The browser marked the public connection as insecure.

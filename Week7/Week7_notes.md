# IT 12 – Week 7 Laboratory
## Configuring and Securing Network Services

### Server Configuration
- Server IP: 192.168.1.150/24
- Gateway: 192.168.1.1

## Part 1 – DNS Configuration

Installed BIND9:

sudo apt update
sudo apt install bind9 bind9utils -y

Configured the example.local DNS zone in /etc/bind/named.conf.local.

Created the zone database:

/etc/bind/db.example.local

Checked the zone configuration:

sudo named-checkzone example.local /etc/bind/db.example.local

Restarted BIND9:

sudo systemctl restart bind9

Tested DNS:

nslookup www.example.local 127.0.0.1

Result:

www.example.local → 192.168.1.150

## Part 2 – DHCP Configuration

Installed the DHCP server:

sudo apt install isc-dhcp-server -y

Configured the DHCP network:

Subnet: 192.168.1.0/24
Range: 192.168.1.160 - 192.168.1.170
Gateway: 192.168.1.1
DNS: 8.8.8.8, 8.8.4.4

Restarted the DHCP service:

sudo systemctl restart isc-dhcp-server

The DHCP service was successfully running.

## Part – HTTP Service

Installed and checked Apache:

sudo apt install apache2 -y
systemctl status apache2

Apache was active and running.

The web server was successfully accessed using:

http://192.168.1.150

## Part 4 – FTP Service

Installed vsftpd:

sudo apt install vsftpd -y

Configured /etc/vsftpd.conf with:

write_enable=YES

Restarted the service:

sudo systemctl restart vsftpd

FTP was tested using:

ftp 192.168.1.150

## Part 5 – Securing Services

Restricted vsftpd to the server interface:

listen_address=192.168.1.150

Configured the UFW firewall:

sudo ufw allow 22/tcp
sudo ufw allow 5/tcp
sudo ufw allow 80/tcp
sudo ufw allow 21/tcp
sudo ufw enable
sudo ufw status

The firewall was active with the following services allowed:

- SSH – Port 22
- DNS – Port 5
- HTTP – Port 80
- FTP – Port 21

## Part 6 – Student Exercise

Created the internal DNS zone:

company.local

Created and checked the zone file:

sudo named-checkzone company.local /etc/bind/db.company.local

Restarted BIND9 and tested the DNS record:

sudo systemctl restart bind9
nslookup www.company.local 127.0.0.1

Result:

www.company.local → 192.168.1.150

The DHCP range was configured as:

192.168.1.160 - 192.168.1.170

The Apache default page was replaced with a company intranet page displaying:

Welcome to Company Intranet
Server IP: 192.168.1.150

FTP was enabled and restricted to the server's local network interface.

## Final Verification

The following network services were configured and tested:

- BIND9 DNS
- DHCP
- Apache HTTP
- vsftpd FTP
- UFW Firewall
- example.local DNS
- company.local DNS
- Company Intranet webpage

## Reflection

I learned how to configure different network services in Ubuntu Server. I configured DNS, DHCP, Apache, and FTP services. I also used UFW to control access to network ports. This activity helped me understand how different server services work together on a network.
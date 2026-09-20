# IT 123 -- Week 6 Laboratory Report

## Network Configuration and Troubleshooting
Student: Earl Clester Barde
Platform: Ubuntu Server

## 1. Network Information
Commands used:

```
ip a
ip route
cat /etc/resolv.conf
```
The main interface was `enp0s3`. The server initially used DHCP with IP
`192.168.1.36/24` and gateway `192.168.1.1`.

Screenshots:
Insert Part 1 screenshots here.

## 2. Static IP Configuration
The Netplan file used was:

```
/etc/netplan/00-installer-config.yaml
```
The server was changed to:

- IP: `192.168.1.150/24`
- Gateway: `192.168.1.1`
- DNS: `8.8.8.8`
The static IP was verified with:

```
ip a
ip route
```
The gateway and Internet were tested with:

```
ping -c 4 192.168.1.1
ping -c 4 8.8.8.8
ping -c 4 google.com
```
All tests had 0% packet loss.

Screenshots:
Insert static Netplan, IP, route, and ping screenshots here.

## 3. DHCP Configuration
The Netplan configuration was changed back to DHCP:

```
network:
  version: 2
  ethernets:
    enp0s3:
      dhcp4: true
      dhcp6: true
```
After applying the configuration, the server received:

```
192.168.1.36/24
```
The address was shown as dynamic, confirming DHCP was working.

Screenshots:
Insert DHCP configuration, `ip a`, and `ip route` screenshots here.

## 4. Connectivity Tests
The following commands were completed:

```
ping -c 4 192.168.1.1
traceroute google.com
nslookup google.com
ss -tuln
```
The gateway ping had 0% packet loss. Traceroute reached Google, DNS
successfully resolved `google.com`, and `ss` showed SSH listening on
port 22.

Screenshots:
Insert ping, traceroute, nslookup, and ss screenshots here.

## 5. Windows Connectivity Test
The Windows host tested the Ubuntu Server:

```
ping 192.168.1.36
```
Result: 4 sent, 4 received, 0% loss, with an average of about 2
ms.

Screenshot:
Insert Windows ping screenshot here.

## 6. Student Exercise
Server A: Static IP `192.168.1.150/24` --- completed and tested.

Server B: A second Ubuntu Server was required for the DHCP test, but
only one Ubuntu Server VM was available. The Windows host was used for
an additional connectivity test instead. The Server B requirement was
therefore not completed.

## 7. Challenges
I had a problem with Netplan because the YAML indentation was incorrect.
I fixed the spacing and the static IP configuration worked. I also
learned how to test network connections using Linux commands.

## 8. Reflection
I learned how to configure static and DHCP network settings in Ubuntu
Server. I also learned how to test the gateway, Internet, and DNS. The
Netplan problem was hard at first, but I fixed it. These skills can help
me manage Linux servers.

## 9. Conclusion
The main network configuration and testing tasks were completed
successfully. The server worked with both static IP and DHCP settings.
The Server B exercise was not completed because a second Ubuntu Server
was unavailable.

IT 123 – Week 5 Notes
System Initialization and Service Management

Part 1 – Boot Targets
systemctl get-default
systemctl list-units --type=target
sudo systemctl isolate rescue.target
sudo systemctl isolate multi-user.target
- Default boot target: graphical.target
- Checked available systemd targets.

Part 2 – SSH Service Management
systemctl list-units --type=service --state=running
systemctl status ssh
sudo systemctl start ssh
sudo systemctl stop ssh
sudo systemctl restart ssh
sudo systemctl enable ssh
sudo systemctl disable ssh
systemctl is-enabled ssh
- Tested starting, stopping, restarting, enabling, and disabling SSH.
- Verified service status after each action.

Part 3 – Troubleshooting
sudo systemctl stop ssh
systemctl status ssh
journalctl -u ssh --since "5 minutes ago"
sudo systemctl start ssh
- Checked the inactive SSH service and reviewed its systemd logs.
- Started SSH again successfully.

Part 5 – Student Exercise
sudo apt update
sudo apt install apache2 vsftpd -y
sudo systemctl enable apache2
sudo systemctl disable vsftpd
systemctl is-enabled apache2
systemctl is-enabled vsftpd
sudo reboot

Final verification:
apache2: enabled
vsftpd: disabled

Reflection
I learned how systemd manages services in Ubuntu Server. I practiced starting, stopping, restarting, enabling, and disabling services. I also learned how to check service logs when a service is stopped. These skills can help me manage and troubleshoot Linux servers.

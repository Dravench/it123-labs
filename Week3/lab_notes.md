IT 123 – Week 3 Laboratory Report
User and Group Management in Ubuntu Server

1. Users Created
- student2
- faculty2
- student4

2. Groups Created
- labusers
- facultygrp
- studentgrp

3. Group Assignments
- student2 → labusers
- faculty2 → facultygrp
- student4 → studentgrp

4. Directory Permissions

/labdata
- Owner: root
- Group: labusers
- Permission: 770

/facultydata
- Owner: root
- Group: facultygrp
- Permission: 770

/studentdata
- Owner: root
- Group: studentgrp
- Permission: 750

5. Permission Testing

- student2 was able to create a file in /labdata when permission was 770.
- student2 was denied write access after /labdata was changed to 750.
- faculty2 was able to write to /facultydata.
- faculty2 was denied access to /studentdata.
- student4 was able to read /studentdata.
- student4 was denied write access to /studentdata.
- student4 was denied write access to /facultydata.

6. Conclusion

The Ubuntu Server user and group management tasks were completed successfully. Users were assigned to groups, directories were configured with different permissions, and access restrictions were tested using the created accounts.
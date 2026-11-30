# Week 3 - Day 4: DHCP and IP Configuration

## Objective
To understand how DHCP automatically assigns IP addresses and how network configuration information is provided to a device.

## Topics Covered
- Studied the purpose of DHCP.
- Learned the four stages of the DHCP process (DORA):
  - Discover
  - Offer
  - Request
  - Acknowledge
- Understood how a DHCP server assigns IP addresses to clients.
- Studied DHCP leases and their duration.
- Reviewed subnet mask, default gateway, and DNS information.

## Practical Work
- Inspected the DHCP lease information on Kali Linux.
- Used the following command:

```bash
sudo cat /var/lib/dhcp/dhclient.leases

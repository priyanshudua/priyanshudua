# IT support practice labs

Three offline Python exercises with fictional tickets and devices. These AI-assisted examples demonstrate troubleshooting decisions. They do not change accounts, contact hosts or install patches.

## Run the demos

From this directory with Python 3.9+ installed, run the commands below. On Windows you can use `py` in place of `python`. No packages or administrator access required.

```sh
python helpdesk.py
python network.py
python inventory.py
python -m unittest -v helpdesk network inventory
```

The suite contains 10 tests. Try changing one input at a time and predict how the output will change.

## 1. [Help desk ticket triage](helpdesk.py)

A desk has four open tickets. A site outage blocks work, a single user is locked out, a team has slow file access and one printer is offline. This example uses a local priority policy.

| Impact | Blocked | Workaround available |
| --- | --- | --- |
| Site | P1 | P3 |
| Team | P2 | P3 |
| Individual | P2 | P4 |

The queue should read HD-102, HD-103, HD-104, HD-101. Ties retain arrival order.

**Practice handoff for HD-102** — Staff report that the portal is unavailable across the site. Confirm with a second department and check the service status page. Escalate to the incident lead with the first reported time and error text. Update users in 15 minutes. Before closure, ask both departments to complete a normal transaction and document the result.

**Try it** — Give the locked-out user a working alternative. Explain why their ticket moves down the queue.

## 2. [Network troubleshooting](network.py)

Five saved observations suggest different next checks. PC-01 has a link-local address, so inspect its DHCP lease. PC-02 needs a local network check. PC-03 can reach the gateway but the service may be down. PC-04 reaches the service by IP while name resolution fails. PC-05 passes both checks.

**Practice ticket for PC-04** — Compare the configured resolver in `ipconfig /all` with the expected configuration. On an authorized lab PC, use `nslookup` with the lab service name. Record the resolver, answer and timestamp. If an issue persists across multiple clients, send the observations to the network team. Confirm recovery by opening the application by name.

**Try it** — Change only the gateway check on PC-05 to False. A gateway can ignore ping while forwarding traffic, so a successful service check still matters.

## 3. [Endpoint inventory automation](inventory.py)

The script flags devices below 10% free disk space or more than 30 days since patching. These are sample review thresholds. LAB-01 needs storage review, LAB-02 needs a patch check and LAB-04 needs both. LAB-03 is exactly on both boundaries and stays off the list.

To test another dataset, save the example below as `devices.csv` and run `python inventory.py devices.csv`.

```csv
asset,free_gb,total_gb,days_since_patch
TEST-01,20,200,31
TEST-02,10,200,7
```

Use whole numbers and unique anonymous asset IDs. Keep real device inventories out of public repositories. Confirm findings against the endpoint manager before scheduling maintenance. Repeat the export after maintenance to check whether flags cleared.

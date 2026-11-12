# UI and UX Design

How the interface is organized, what each screen shows in each state, and why. Screenshots
of the running application are in [`screenshots/application/`](../screenshots/application/);
they are produced by `npm run screenshots`, which drives the real application.

## Principles

- **One dashboard per role.** Customers and farmers each get a dashboard with tabs, so the
  next task is always one click away and nobody sees controls they cannot use.
- **Every list has four states.** Loading, empty, error with a retry, and loaded. An empty
  list explains what will appear there and how to get it.
- **Dead ends lead somewhere.** An empty product search offers to request the crop; an
  empty demand list explains where demand comes from; a notification about a new offer
  links to where it can be joined.
- **Forms check before sending** and show the server's own message when it refuses.
- **Accessible by construction.** Every input has a label, buttons that repeat on a list
  carry the item's name ("Reserve Sweet Potatoes"), and status messages use live regions.
  The browser tests find every control by role and name, so a missing label fails a test.
- **Location is asked for, not taken.** Customers type coordinates or choose "Use my current
  location"; the browser's position is rounded to about 100 meters before it is sent.

## Navigation

```mermaid
flowchart TB
    home["/ Home"] --> login["/login"]
    home --> register["/register"]
    login --> customer
    login --> farmer
    register --> customer
    register --> farmer

    subgraph customer ["Customer dashboard /customer"]
        products["Products: search and reserve"]
        experiences["Farm experiences"]
        requests["Crop requests"]
        offers["Grow offers and my commitments"]
        polls["Crop polls"]
        reservations["My reservations"]
    end

    subgraph farmer ["Farmer dashboard /farmer"]
        farm["Farm and products"]
        events["Farm events"]
        god["Grow-On-Demand: demand and offers"]
        fpolls["Crop polls"]
        freservations["Reservations"]
    end

    products -- "empty search: Request this crop" --> requests
    notifications["/notifications"] -- "Browse grow offers" --> offers
    offers --> cjourney["/customer/grow-offers/:id crop journey"]
    god --> fjourney["/farmer/grow-on-demand/:id post updates"]
```

The header shows the signed-in name, a Dashboard link for the user's role, Notifications
with the unread count, and Logout. Visitors see Login and Register.

## Screens and states

| Screen | Route | Loaded | Empty | Screenshot |
| ------ | ----- | ------ | ----- | ---------- |
| Home | `/` | What Farm2Local offers | | `01-home` |
| Register, Login | `/register`, `/login` | Form; the server's message on failure | | `02-register` |
| Product search | `/customer` | Results with farm, distance, price, stock; reserve inline | Before a search: "Enter your location and choose a radius…". No results: "No nearby farms currently have this crop." with **Request this crop** | `06`, `07`, `09` |
| Farm experiences | `/customer/experiences` | Events with places left; book a party inline | "No upcoming farm experiences within N miles." | `08` |
| Crop requests | `/customer/crop-requests` | Request form; my requests with status | "You have not requested any crops yet…" | `10`, `11` |
| Grow offers | `/customer/grow-offers` | Nearby offers with progress; join inline; my commitments | "No grow offers within N miles yet." / "You have not joined any grow offers yet." | `15` |
| Crop journey | `/customer/grow-offers/:id`, `/farmer/grow-on-demand/:id` | Offer, progress and updates; farmers also post updates | "No updates yet…" | `16`, `18` |
| My reservations | `/customer/reservations` | Product and experience reservations with cancel | "You have not reserved any products yet…" | `19` |
| Farm and products | `/farmer` | Farm profile; products with stock controls | "You have not set up your farm yet" with **Create Farm**; "You have not listed any products yet" | `03`, `04` |
| Farm events | `/farmer/events` | Events with places taken | Explains how to add one | `05` |
| Grow-On-Demand | `/farmer/grow-on-demand` | Local demand as totals; my offers with progress | "No unmet crop requests near your farm right now…" / "You have not created any grow offers yet…" | `12`, `13` |
| Reservations | `/farmer/reservations` | Reservations with confirm, complete, cancel | Explains when they appear | `20` |
| Notifications | `/notifications` | Newest first, unread marked **New**, mark one or all read | "You have no notifications yet. When a farmer offers to grow a crop you asked for…" | `14`, `17` |

Every screen that loads data shows "Loading…" while it waits. When loading fails it says
what could not be loaded and offers **Try again**. Successful actions confirm in place,
for example "Reserved 5 lb for pickup on …" or "Your request for Bok Choy has been sent.".

## The assignment improvement in the interface

The customer journey after a request used to stop at "Open". It now continues:

| Step | Before | After |
| ---- | ------ | ----- |
| Farmer creates an offer for a requested crop | Nothing visible to the customer | The header count rises, for example "Notifications 1" |
| Customer opens Notifications | Only notifications about offers already joined | "Eno River Farm is offering to grow Bok Choy, which you asked for. Join the offer under Grow offers." with **Browse grow offers** (screenshot `14`) |
| Customer follows the link | The customer had to think of opening Grow offers | Lands on the grow-offer search, enters or confirms a location, and joins (`15`) |

Design decisions:

- **A link to the search, not to the offer.** The offer's own page is its crop journey,
  which has no way to join; joining happens from the search. A direct link to the offer
  would also need a new column on notifications.
- **Only this type gets the link.** The other notifications are about offers the customer
  already joined, so a link to the search would mislead.
- **The page's subtitle was rewritten** from "News about the crops you committed to" to
  "News about crops you asked for or committed to", because the old wording became false.
  Reviewing the screenshots caught it, not the tests.

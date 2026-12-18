"""Customer service ticket system using a FIFO queue.

Run:
    python customer_service_queue.py
"""

from __future__ import annotations
from collections import deque
from dataclasses import dataclass
from typing import Deque, Optional


@dataclass
class Ticket:
    ticket_number: int
    customer_name: str
    issue: str


class CustomerServiceQueue:
    """First-In, First-Out (FIFO) queue of customer support tickets."""

    def __init__(self) -> None:
        self._waiting: Deque[Ticket] = deque()
        self._next_ticket_number = 1

    def add_customer(self, customer_name: str, issue: str) -> Ticket:
        """Add a customer at the rear of the queue. O(1)."""
        ticket = Ticket(self._next_ticket_number, customer_name, issue)
        self._next_ticket_number += 1
        self._waiting.append(ticket)
        print(f"Added ticket #{ticket.ticket_number} for {ticket.customer_name}")
        return ticket

    def serve_next(self) -> Optional[Ticket]:
        """Serve and remove the customer at the front. O(1)."""
        if not self._waiting:
            print("No customers are waiting.")
            return None
        ticket = self._waiting.popleft()
        print(f"Now serving #{ticket.ticket_number}: {ticket.customer_name} — {ticket.issue}")
        return ticket

    def peek_next(self) -> Optional[Ticket]:
        """View the next ticket without removing it. O(1)."""
        return self._waiting[0] if self._waiting else None

    def show_waiting_customers(self) -> None:
        if not self._waiting:
            print("Queue is empty.")
            return
        print("WAITING QUEUE (front → rear)")
        for ticket in self._waiting:
            print(f"#{ticket.ticket_number}: {ticket.customer_name} — {ticket.issue}")

    def __len__(self) -> int:
        return len(self._waiting)


def main() -> None:
    service_desk = CustomerServiceQueue()
    service_desk.add_customer("Asha", "Fee payment query")
    service_desk.add_customer("Rahul", "Library account issue")
    service_desk.add_customer("Meera", "ID card replacement")

    print()
    service_desk.show_waiting_customers()

    print("\nNext customer:", service_desk.peek_next())
    print()
    service_desk.serve_next()
    service_desk.serve_next()

    print("\nRemaining customers:")
    service_desk.show_waiting_customers()
    print(f"\nCustomers still waiting: {len(service_desk)}")


if __name__ == "__main__":
    main()

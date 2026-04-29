import os
import django
from decimal import Decimal

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'neelgund_backend.settings')
django.setup()

from agents.models import LeadPlotAssignment, LeadPlotPayment
from admin_part.models import ProjectPaymentPhase

def debug_assignment(assignment_id):
    try:
        assignment = LeadPlotAssignment.objects.get(id=assignment_id)
        print(f"Assignment ID: {assignment.id}")
        print(f"Plot Price (String): {assignment.plot.price}")
        print(f"Is Negotiated: {assignment.is_negotiated}")
        print(f"Negotiated Price (String): {assignment.negotiated_price}")
        print(f"Negotiated Price (Value): {assignment.negotiated_price_value}")
        
        from agents.models import parse_price
        plot_price = parse_price(assignment.plot.price)
        if assignment.is_negotiated and assignment.negotiated_price:
            plot_price = parse_price(assignment.negotiated_price)
        print(f"Calculated Plot Price (Decimal): {plot_price}")
        
        payments = LeadPlotPayment.objects.filter(lead_plot=assignment)
        print(f"Number of payments: {payments.count()}")
        for p in payments:
            print(f"  - Phase: {p.phase.activity}, Paid: {p.paid}, Amount Paid: {p.amount_paid}")
            
        total_paid = sum(p.amount_paid for p in payments if p.paid)
        print(f"Total Paid: {total_paid}")
        print(f"Total Balance: {plot_price - total_paid}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    debug_assignment(53)

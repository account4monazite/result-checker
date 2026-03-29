import fitz  # PyMuPDF
import re
import os

PDF= os.path.expanduser(r"~/Downloads/result.pdf")

def find_gpa(seat_no):
    if not os.path.isfile(PDF):
        print(f"File not found: {PDF}")
        return

    doc = fitz.open(PDF)
    
    for page in doc:
        text_instances = page.search_for(seat_no)
        
        for inst in text_instances:
 
            search_area = fitz.Rect(400, inst.y1, page.rect.width, inst.y1 + 180)
            
            block_text = page.get_text("text", clip=search_area)
            
            gpa_match = re.findall(r"\d+\.\d{5}", block_text)
            
            if gpa_match:
                print(f"Seat No: {seat_no} | GPA: {gpa_match[-1]}")
                doc.close()
                return

    print(f"GPA for seat number {seat_no} not found.")
    doc.close()

seat = input("Enter seat number: ").strip()
find_gpa(seat)
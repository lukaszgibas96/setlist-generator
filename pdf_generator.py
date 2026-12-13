from fpdf import FPDF
from fpdf.enums import Align
from PIL import Image
import datetime as dt
import sys
import os

location = os.path.dirname(os.path.abspath(__file__))
image_location = os.path.join(location,"assets/logo.png")



main_font_size = 22
title_font_size = 20
def generate_pdf_file(date,
                      place,
                      soundcheck,
                      intro,
                      setlist, 
                      setlist_duration,
                      bis):
    
    pdf = FPDF()
# Add font to project
    font_name = "Tippa"
    try:
        pdf.add_font(
                    family= font_name,
                    fname= os.path.join(location,"assets/Tippa.ttf")
                    )
    except FileNotFoundError:
        font_name = "Times"
                    
    pdf.set_char_spacing(-1)

    pdf.add_page()

# Add and position logo
    try:
        pdf.image(  name= image_location,
                    x = Align.C,
                    y = 5,
                    w = 200
                    )
    except FileNotFoundError:
        sys.exit(f"Logo not found.Please, add the logo.png to assets folder.")
# Add place
    pdf.set_font(font_name, size = 35)
    pdf.set_y(65)
    pdf.cell(
            text = f"{place}",
            align = "C",
            center = True,
            new_y= "NEXT"
            )
    pdf.ln(7)
# Add time
    pdf.set_font(font_name, size = 20)
    pdf.cell(
            text = f"{convert_date_to_display_format(date)}r",
            align = "C",
            center = True,
            new_y= "NEXT"
            )
    pdf.ln(10)
# Add soundcheck
    pdf.line(5,pdf.get_y(),200,pdf.get_y())
    pdf.ln(5)
    pdf.set_font(font_name, size = title_font_size)
    soundcheck_text = "soundcheck:"
    text_width = pdf.get_string_width(soundcheck_text)
    pdf.cell(
            w=text_width,
            text= soundcheck_text,
            align= "L",
            )
    pdf.set_x(pdf.get_x() + 10)
    pdf.cell(
            
            text= f"{convert_number_to_roman(soundcheck["number"])} - {soundcheck["title"]} ",
            align= "L",
            new_y= "NEXT"
            )
    pdf.ln(5)
# Add setlit
    pdf.line(5,pdf.get_y(),200,pdf.get_y())
    pdf.ln(5)
    pdf.set_font(font_name, size = title_font_size)
    pdf.cell(w=0, text= "setlist: ", align= "L",new_y= "NEXT" )
    pdf.ln(10)
    pdf.set_font(font_name, size = title_font_size)
    pdf.set_x(38)
    pdf.cell(
            w= 0,
            text = f"intro: ({intro})",
            align= "L",
            new_y= "NEXT"
            )
    pdf.ln(5)
    pdf.set_font(font_name, size = main_font_size)
    for row in setlist:
        pdf.set_x(60)
        pdf.cell(text = convert_number_to_roman(row["number"]),
                w = 0,
                align = "L",
                )
        pdf.set_x(85)
        pdf.cell(text = f"-  {row["title"]}",
                w = 0,
                align = "L",
                new_y= "NEXT"
                )
        pdf.ln(5)
    pdf.ln(10)
    pdf.line(x1= 5, y1= pdf.get_y(), x2= 200, y2= pdf.get_y())

# Add bis
    pdf.set_font(font_name, size = title_font_size)
    pdf.ln(5)
    pdf.cell(w=0, text= "bis: ", align= "L", new_y= "NEXT")
    pdf.ln(5)
    pdf.set_font(font_name, size = main_font_size)
    for row in bis:
        pdf.set_x(60)
        pdf.cell(text = convert_number_to_roman(row["number"]),
                w = 0,
                align = "L"
                )
        pdf.set_x(85)
        pdf.cell(text = f"-  {row["title"]}",
                w = 0,
                align = "L",
                new_y= "NEXT"
                )
        pdf.ln(5)

# Save pdf file
    file_name = f"{date}_souldrone_{sanitize_place_name(place)}_setlist_{convert_setlist_duration_to_rounded_minutes(setlist_duration)}min.pdf"
    os.makedirs(f"{location}/output",exist_ok=True)
    pdf.output(os.path.join(location,f"output/{file_name}"))
    return file_name



# ======================= Sub-function definition

def convert_date_to_display_format(date):

    year, month, day = date.split("-")
    d = dt.date(int(year), int(month), int(day))
    display_date = d.strftime("%d.%m.%Y")
    return display_date

def convert_setlist_duration_to_rounded_minutes(setlist_duration):

    minutes, seconds = convert_sec_to_time(setlist_duration)
    if seconds > 0:
        minutes += 1

    return minutes

def convert_sec_to_time(sec_time):
    minutes = sec_time // 60
    seconds = sec_time % 60

    return minutes, seconds

roman_number = [ 
        {"n": 1, "rn": "I"},
        {"n": 2, "rn": "II"},
        {"n": 3, "rn": "III"},
        {"n": 4, "rn": "IV"},
        {"n": 5, "rn": "V"},
        {"n": 6, "rn": "VI"},
        {"n": 7, "rn": "VII"},
        {"n": 8, "rn": "VIII"},
        {"n": 9, "rn": "IX"},
        {"n": 10, "rn": "X"}
            ]

def convert_number_to_roman(number):
    
    if 0 < int(number) < 40:
        if 0 < int(number) <= 10:
            convert_number = find_number_of_unit(number)
            return convert_number

        else:
            tens = int(number[0])
            ones = int(number[1])

            convert_number = tens * "X" + find_number_of_unit(ones)
            return convert_number

def find_number_of_unit(number):
    if int(number) == 0:
        return ""
    
    for row in roman_number:
        if row["n"] == int(number):
            return row["rn"]

def sanitize_place_name(place):
    place = place.replace(" ", "_")
    return place
# =======================


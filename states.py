from reportlab.pdfgen.canvas import Canvas
c = Canvas("states.pdf", pagesize=(444,86))
c.setTitle("Local connections in two dimensions")
c.setAuthor("Codex")
for i, name in enumerate(['Turn A','Turn B','Straight crossing','Junction']):
    c.saveState()
    c.translate(55.5+111*i,49)
    c.setLineWidth(2.0)
    c.setLineCap(1)
    if i<2:
        c.saveState()
        c.rotate(90*i)
        for j in range(2):
            c.bezier(0,26,0,10,10,0,26,0)
            c.rotate(180)
        c.restoreState()
    else:
        c.line(-26,0,26,0)
        if i==2:
            c.setLineWidth(7)
            c.setStrokeColorRGB(1,1,1)
            c.line(0,-10,0,10)
            c.setLineWidth(2)
            c.setStrokeColorRGB(0,0,0)
        c.line(0,-26,0,26)
        if i==3:
            c.circle(0,0,4,stroke=0,fill=1)
    c.setFont('Helvetica',10)
    c.drawCentredString(0,-43,name)
    c.restoreState()
c.showPage()
c.save()

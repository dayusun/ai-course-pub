"""Build a synthetic manuscript .docx with two reviewer comments (python-docx >= 1.2)."""
from docx import Document

d = Document()
d.add_heading("Walking and blood pressure: a randomized trial (synthetic)", level=1)
d.add_heading("Methods", level=2)
p = d.add_paragraph()
r1 = p.add_run("We randomized 300 adults with stage 1 hypertension to a walking program or usual care. ")
r2 = p.add_run("The primary outcome was the change in systolic blood pressure (SBP) from baseline to week 24.")
d.add_heading("Results", level=2)
p = d.add_paragraph()
r3 = p.add_run("At week 24, the mean change in SBP was -9.9 mmHg with walking and -5.0 mmHg with usual care "
               "(difference -4.91 mmHg; 95% CI -6.93 to -2.88). ")
r4 = p.add_run("Walking also reduced cardiovascular events (risk ratio 0.42; 95% CI 0.18 to 1.01).")
d.add_comment([r2], text="How were participants without a week-24 measurement handled? "
              "139 and 117 of 150 attended.", author="Reviewer 2", initials="R2")
d.add_comment([r4], text="The CI includes 1. Is 'reduced' justified?", author="Reviewer 2", initials="R2")
d.save("manuscript.docx")
print("saved")

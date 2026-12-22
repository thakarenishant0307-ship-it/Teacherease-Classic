from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


OUTPUT = "Smart_Question_Paper_Generation_Meeting_Report.pdf"
PROJECT_TITLE = "Smart Question Paper Generation"
INSTITUTE = "P. R. Pote Patil College of Engineering & Management, Amravati"


class ReportDocTemplate(BaseDocTemplate):
    def __init__(self, filename, **kwargs):
        super().__init__(filename, pagesize=A4, **kwargs)
        frame = Frame(
            20 * mm,
            18 * mm,
            A4[0] - 40 * mm,
            A4[1] - 36 * mm,
            id="normal",
        )
        self.addPageTemplates(
            [
                PageTemplate(
                    id="report",
                    frames=frame,
                    onPage=self.draw_page,
                )
            ]
        )

    def draw_page(self, canvas, doc):
        canvas.saveState()
        width, height = A4
        canvas.setStrokeColor(colors.HexColor("#B8C2CC"))
        canvas.setLineWidth(0.5)
        canvas.line(20 * mm, height - 14 * mm, width - 20 * mm, height - 14 * mm)
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.HexColor("#5B6570"))
        canvas.drawString(20 * mm, height - 11 * mm, "SMART QUESTION PAPER GENERATION")
        if doc.page > 1:
            canvas.drawRightString(width - 20 * mm, 11 * mm, f"Page {doc.page}")
            canvas.line(20 * mm, 15 * mm, width - 20 * mm, 15 * mm)
        canvas.restoreState()


styles = getSampleStyleSheet()
styles.add(
    ParagraphStyle(
        name="CoverInstitute",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=13,
        leading=18,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#243B53"),
        spaceAfter=8,
    )
)
styles.add(
    ParagraphStyle(
        name="CoverTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=25,
        leading=31,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#17324D"),
        spaceAfter=10,
    )
)
styles.add(
    ParagraphStyle(
        name="CoverSubtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=15,
        leading=20,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#52606D"),
        spaceAfter=18,
    )
)
styles.add(
    ParagraphStyle(
        name="Section",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=15,
        leading=19,
        textColor=colors.HexColor("#17324D"),
        spaceBefore=8,
        spaceAfter=9,
    )
)
styles.add(
    ParagraphStyle(
        name="Meeting",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=12.5,
        leading=16,
        textColor=colors.HexColor("#0B7285"),
        spaceBefore=8,
        spaceAfter=5,
    )
)
styles.add(
    ParagraphStyle(
        name="Body",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=10.2,
        leading=14.2,
        alignment=TA_JUSTIFY,
        textColor=colors.HexColor("#263238"),
        spaceAfter=5,
    )
)
styles.add(
    ParagraphStyle(
        name="ReportBullet",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=10,
        leading=13.5,
        leftIndent=13,
        firstLineIndent=-8,
        alignment=TA_LEFT,
        textColor=colors.HexColor("#263238"),
        spaceAfter=3,
    )
)
styles.add(
    ParagraphStyle(
        name="Small",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=9,
        leading=12,
        textColor=colors.HexColor("#52606D"),
        alignment=TA_LEFT,
    )
)
styles.add(
    ParagraphStyle(
        name="TableCell",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=9.4,
        leading=12.5,
        textColor=colors.HexColor("#263238"),
    )
)


def p(text, style="Body"):
    return Paragraph(text, styles[style])


def bullet(text):
    return p(f"• {text}", "ReportBullet")


def meeting(number, heading, points):
    content = [p(f"Meeting {number}: {heading}", "Meeting")]
    content.extend(bullet(point) for point in points)
    return KeepTogether(content)


story = []

# Cover page
story.extend(
    [
        Spacer(1, 25 * mm),
        p(INSTITUTE, "CoverInstitute"),
        p("Department of Computer Science & Engineering", "CoverInstitute"),
        Spacer(1, 22 * mm),
        p("PROJECT MEETING REPORT", "CoverSubtitle"),
        p(PROJECT_TITLE, "CoverTitle"),
        p("Community Engagement Project", "CoverSubtitle"),
        Spacer(1, 18 * mm),
        Table(
            [
                [p("<b>Project Guide</b>", "TableCell"), p("Prof M. S. Burange", "TableCell")],
                [p("<b>Academic Session</b>", "TableCell"), p("2026–2027", "TableCell")],
                [p("<b>Report Scope</b>", "TableCell"), p("Guide meetings, decisions and suggestions", "TableCell")],
            ],
            colWidths=[48 * mm, 105 * mm],
            style=TableStyle(
                [
                    ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#EAF4F4")),
                    ("BOX", (0, 0), (-1, -1), 0.7, colors.HexColor("#8FB9C1")),
                    ("INNERGRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#C7DDE0")),
                    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                    ("TOPPADDING", (0, 0), (-1, -1), 8),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                    ("LEFTPADDING", (0, 0), (-1, -1), 9),
                ]
            ),
        ),
        Spacer(1, 18 * mm),
        p(
            "Prepared by the project team for submission to the project guide.",
            "Small",
        ),
        PageBreak(),
    ]
)

# Team and project context
story.append(p("1. Project and Team Details", "Section"))
story.append(
    Table(
        [
            [p("<b>Project Title</b>", "TableCell"), p(PROJECT_TITLE, "TableCell")],
            [p("<b>Guide</b>", "TableCell"), p("Prof M. S. Burange", "TableCell")],
            [p("<b>Project Area</b>", "TableCell"), p("Community Engagement Project – Education Community", "TableCell")],
            [p("<b>Earlier Working Name</b>", "TableCell"), p("TeacherEase", "TableCell")],
        ],
        colWidths=[48 * mm, 105 * mm],
        style=TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#F1F5F8")),
                ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#AAB7C4")),
                ("INNERGRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#D5DDE3")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ]
        ),
    )
)
story.append(Spacer(1, 8))
story.append(p("<b>Team Members</b>", "Body"))
members = [
    "Pradyumna",
    "Aarya",
    "Yashwant",
    "Nishant",
    "Ayush",
    "Vishesh",
    "Satchit",
    "Janhavi",
    "Vaishnavi",
]
member_rows = [[p(f"{i}. {name}", "TableCell") for i, name in enumerate(members[:3], 1)]]
member_rows += [
    [p(f"{i}. {name}", "TableCell") for i, name in enumerate(members[3:6], 4)],
    [p(f"{i}. {name}", "TableCell") for i, name in enumerate(members[6:9], 7)],
]
story.append(
    Table(
        member_rows,
        colWidths=[51 * mm] * 3,
        style=TableStyle(
            [
                ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#AAB7C4")),
                ("INNERGRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#D5DDE3")),
                ("BACKGROUND", (0, 0), (-1, -1), colors.white),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ]
        ),
    )
)
story.append(p("This report records the discussions, decisions, suggestions and follow-up guidance received during the project meetings. It is intentionally written as a meeting record rather than as a description of the implemented solution.", "Body"))

story.append(p("2. Initial Guidance and Problem Statement", "Section"))
story.append(p("During the first discussions, the guide introduced the Community Engagement Project and explained that the project should identify a meaningful problem faced by a community and develop a practical, socially relevant response. The team was asked to work in three groups of three members and study three community areas: education, agriculture and healthcare.", "Body"))
story.append(p("<b>Consolidated problem statement selected for the project:</b>", "Body"))
story.append(
    p(
        "Setting an end-semester question paper manually is slow, error-prone and insecure. The project therefore focuses on the academic problem of making the question-paper preparation process more systematic, dependable and secure.",
        "Body",
    )
)

story.append(p("Problem Statements Considered", "Meeting"))
for text in [
    "<b>Agriculture community</b>",
    "Lack of awareness about crop market prices.",
    "Dependence on middlemen while selling agricultural produce.",
    "Inefficient irrigation systems leading to water and electricity wastage.",
    "<b>Education community</b>",
    "Lack of an efficient complaint-reporting system for institutional infrastructure issues.",
    "Lack of online presence of educational institutions on Google Search and Google Maps.",
    "<b>Healthcare community</b>",
    "Lack of effective digital communication between doctors and patients.",
    "Difficulty finding reliable healthcare information and medical services.",
    "Lack of personalised yoga recommendations based on Ayurvedic Prakriti (Vata, Pitta and Kapha).",
]:
    story.append(bullet(text))

story.append(PageBreak())
story.append(p("3. Point-to-Point Meeting Records", "Section"))

meetings = [
    (
        1,
        "Introduction to the Community Engagement Project",
        [
            "The guide introduced the Community Engagement Project, its purpose and the expected academic and social relevance of the work.",
            "The team was asked to identify practical problems faced by people in different communities instead of selecting a topic only from a technical point of view.",
            "The nine members were organised into three teams, with three members in each team.",
            "The three broad community areas assigned for study were education, agriculture and healthcare.",
            "The guide advised the team to discuss several possible problems before selecting a final project direction.",
            "The members discussed the importance of choosing a problem that could be observed, explained and addressed through a practical project.",
            "The guide also clarified that the project should show community value along with technical learning and teamwork.",
            "The team agreed to collect ideas from all three community areas before making a final selection.",
        ],
    ),
    (
        2,
        "Identification and Selection of the Problem Statement",
        [
            "Each community team presented three possible problem statements for discussion.",
            "The agriculture-related issues discussed were crop-price awareness, dependence on middlemen and inefficient irrigation.",
            "The education-related issues discussed were institutional infrastructure complaint reporting and the lack of online presence of educational institutions.",
            "The healthcare-related issues discussed were doctor–patient communication, access to reliable healthcare information and personalised yoga guidance based on Prakriti.",
            "After comparing relevance, feasibility and usefulness to the education community, the team selected the problem of manual end-semester question-paper setting.",
            "The guide approved the direction and advised the team to study the process carefully before deciding the project scope.",
            "The initial technology discussion covered the proposed application stack and the use of Supabase for backend services.",
            "The team discussed how the selected problem should be converted into a clear project title, objective and scope.",
            "The guide advised the members not to include unrelated features and to keep the first version focused on the selected educational need.",
            "The meeting concluded with the decision to study the existing manual process in detail before finalising the design.",
        ],
    ),
    (
        3,
        "First Demonstration and Change of Project Scope",
        [
            "The team presented an initial demonstration prepared for one subject.",
            "The guide suggested extending the discussion and planning so that the project could support multiple subjects rather than remaining limited to a single subject.",
            "The original working name, TeacherEase, was reviewed and the guide suggested the more descriptive title Smart Question Paper Generation.",
            "The guide advised the team to include user authentication so that access to the project could be controlled.",
            "The team was asked to treat multi-subject support, controlled access and a clear project identity as important points in the next review.",
            "The team discussed how supporting multiple subjects would make the project more useful for an institution instead of one teacher or one course.",
            "The guide emphasised that authentication should be planned as part of the project structure and not added only at the end.",
            "The feedback from this demonstration was recorded as the main direction for the next development and review cycle.",
        ],
    ),
    (
        4,
        "Final Demonstration, User Interface and Intellectual Property Guidance",
        [
            "The team showed the project demonstration to the guide and discussed the overall flow and presentation of the website.",
            "The guide suggested improving the user interface so that the application would be easier to understand and use.",
            "The possibility of obtaining an appreciation letter from IIT was discussed as recognition for the project work.",
            "The guide advised the team to explore applying for copyright protection for the project.",
            "The team noted the need to keep the project documentation, screenshots and presentation material consistent with the final project title.",
            "The guide advised the team to make the important actions and information easy to locate through a clean and understandable interface.",
            "The team discussed that the final demonstration should show both the usefulness of the project and the improvements made after earlier feedback.",
            "The intellectual-property discussion was noted as an important documentation and recognition activity for the project.",
        ],
    ),
    (
        5,
        "CEP Presentation and Synopsis Review",
        [
            "The team discussed the Community Engagement Project presentation and the submission of the project synopsis.",
            "The guide reviewed the synopsis and pointed out corrections needed in its content, structure and wording.",
            "The team discussed how the problem statement, objectives, proposed work and expected outcomes should be presented clearly.",
            "Corrections suggested during the review were recorded for updating the synopsis and presentation.",
            "The guide advised the team to maintain consistency between the synopsis, slides and project demonstration.",
            "The team discussed corrections to the project background, motivation, objectives, methodology and expected outcomes.",
            "The guide advised the members to avoid vague statements and to describe the selected educational problem in direct and simple language.",
            "The corrected synopsis was to be used as a reference while revising the presentation so that both documents would communicate the same project scope.",
        ],
    ),
    (
        6,
        "Suggestions Received After the Presentation",
        [
            "After the presentation, the judges suggested adding a facility to bring questions into the system through CSV and Excel files.",
            "The team discussed this suggestion with the guide to understand its relevance to practical question-bank preparation.",
            "The discussion included the need for a simple input format and careful checking of the data before it is accepted.",
            "The guide advised the team to consider the feature as an improvement to reduce repetitive manual entry.",
            "The team recorded the suggestion for scope planning and future project refinement.",
            "The team discussed that a bulk-import facility could help teachers add a larger number of questions in an organised manner.",
            "The guide advised the members to consider file structure, column names and invalid entries while discussing the proposed import feature.",
            "The suggestion was treated as judge feedback and was added to the list of improvements to be considered in the project documentation.",
        ],
    ),
    (
        7,
        "Application for Participation in Pitchers Game",
        [
            "The team met the guide to submit an application requesting approval to participate in the Pitchers Game competition.",
            "The proposed participation at Government College of Engineering and Management, Amravati, was discussed.",
            "The guide reviewed the purpose of the application and advised the team to follow the required institutional procedure.",
            "The team discussed the importance of presenting the project clearly and carrying the required documents for the competition.",
            "The guide advised the team to complete the application formally and to follow the permission process before attending the event.",
            "The members discussed the purpose of the competition and how participation could provide an opportunity to explain the project to a wider audience.",
            "The team agreed to coordinate the required documents and presentation responsibilities among the members.",
        ],
    ),
    (
        8,
        "Discussion with the Principal and Branch-Level Presentation",
        [
            "The guide instructed the team to present the project to the Principal, Dr. Pradip M. Jawandhiya.",
            "The team was advised to discuss the possibility of extending the project for use in the Computer Science and Engineering branch.",
            "The discussion focused on explaining the usefulness of the project to the department and its possible academic value.",
            "The guide advised the team to obtain feedback from senior authorities before making claims about wider departmental use.",
            "The members discussed how the project could be explained in terms of its usefulness to teachers, departments and the examination process.",
            "The guide advised the team to present the project respectfully and to clearly distinguish the current project scope from possible future expansion.",
            "The meeting highlighted the importance of receiving institutional guidance before discussing branch-level adoption.",
        ],
    ),
    (
        9,
        "Final CEP Presentation and Report Formatting",
        [
            "The guide provided guidance for the final Community Engagement Project presentation.",
            "The team was asked to check the formatting, sequence and overall presentation of the final report.",
            "The guide advised the team to contact Yawale Sir for specific guidance regarding the required formatting.",
            "The team discussed the importance of checking headings, page numbering, alignment, signatures and consistency of terminology.",
            "The final presentation and report were to be reviewed before submission.",
            "The guide advised the team to check the sequence of sections, captions, tables and supporting material in the report.",
            "The members discussed correcting typographical errors and ensuring that the project title and team details appeared consistently.",
            "The team noted the formatting guidance and planned to complete the final review before presenting the report.",
        ],
    ),
    (
        10,
        "Final Report Presentation and Signatures",
        [
            "The team presented the final CEP report to the guide.",
            "The guide reviewed the submitted report and the team discussed the final documentation requirements.",
            "The required signature was obtained on the report after the presentation and review.",
            "The team was advised to preserve the signed report and maintain the final submitted version for institutional records.",
            "The discussion confirmed that the report should represent the final approved version and should not be changed after signing without proper permission.",
            "The team checked that the final documentation reflected the project discussions, presentation guidance and corrections received during the CEP process.",
            "The signed report was treated as an important record of completion of the CEP documentation activity.",
        ],
    ),
    (
        11,
        "Participation in Avishkar 2026–27",
        [
            "The guide advised the team to participate in Avishkar 2026–27 at the district-level project competition at SIPNA.",
            "The team discussed the opportunity to present the project outside the regular academic evaluation.",
            "The guide advised the members to prepare a concise explanation of the problem, project significance and key points for evaluation.",
            "The team noted the need to keep the presentation, report and demonstration aligned before participating.",
            "The guide advised the team to prepare for questions about the selected problem, the project’s relevance and the reason for the chosen approach.",
            "The members discussed presenting the project in a concise manner suitable for a district-level evaluation.",
            "The team recorded the participation guidance and agreed to use the final report and presentation as the basis for preparation.",
        ],
    ),
]

for item in meetings:
    story.append(meeting(*item))

story.append(Spacer(1, 8))
story.append(p("4. Overall Guidance Received", "Section"))
for text in [
    "Select a project problem that is socially relevant, clearly defined and feasible within the available time.",
    "Keep the problem statement, objectives, project title, synopsis and presentation consistent.",
    "Use feedback from demonstrations, judges and institutional authorities to improve the project direction.",
    "Maintain proper documentation of reviews, corrections, approvals, signatures and competition participation.",
    "Present the project in a clear, concise and professional manner during academic and external evaluations.",
]:
    story.append(bullet(text))

story.append(Spacer(1, 10))
story.append(
    p(
        "Prepared for submission to the project guide. This report records the eleven meetings and the guidance received during the project journey.",
        "Small",
    )
)


if __name__ == "__main__":
    document = ReportDocTemplate(OUTPUT, title=f"{PROJECT_TITLE} - Meeting Report", author="Project Team")
    document.build(story)
    print(OUTPUT)

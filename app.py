from flask import Flask, flash, redirect, render_template, request, url_for, abort

app = Flask(__name__)
app.secret_key = "megha_wisdom_secret_key"


@app.route("/")
def home():
  return render_template("index.html")


@app.route("/solutions")
def solutions():
  return render_template("solutions.html")


@app.route("/industries")
def industries():
  return render_template("industries.html")


@app.route("/products")
def products():
  return render_template("products.html")


@app.route("/about")
def about():
  return render_template("about.html")

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # Retrieve form data matching the input field names in contact.html
        name = request.form.get('name')
        email = request.form.get('email')
        company = request.form.get('company', 'N/A')
        message_content = request.form.get('message')

        # Email Server Configuration (Replace with your SMTP credentials or use environment variables)
        smtp_server = "smtp.gmail.com"
        smtp_port = 587
        sender_email = "your-email@gmail.com"          # The email account sending the notification
        sender_password = "your-email-app-password"   # Use an App Password if using Gmail with 2FA
        recipient_email = "hello@meghawisdom.com"     # Destination inbox

        try:
            # Create the email message structure
            msg = MIMEMultipart()
            msg['From'] = sender_email
            msg['To'] = recipient_email
            msg['Subject'] = f"New Inquiry from {name} - {company}"

            # Email Body format
            body = f"""
New message received from the Megha Wisdom contact form:

----------------------------------------
Name: {name}
Email: {email}
Company: {company}
----------------------------------------

Message:
{message_content}
            """
            msg.attach(MIMEText(body, 'plain'))

            # Connect to SMTP server and send
            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls() # Upgrade insecure connection to secure TLS
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, recipient_email, msg.as_string())
            server.quit()

            flash('Your message has been sent successfully!', 'success')
        except Exception as e:
            flash(f'Failed to send message. Error: {str(e)}', 'error')

        return redirect(url_for('contact'))

    return render_template('contact.html')



@app.route("/project/<int:project_id>")
def project_detail(project_id):
  projects_data = {
      1: {
          "title": "AI-Powered Cloud Scheduler",
          "category": "Cloud & AI Infrastructure",
          "desc": (
              "An intelligent workload orchestration platform utilizing"
              " predictive analytics to optimize cloud resource allocation"
              " dynamically across multi-region enterprise clusters."
          ),
          "tech": "Python, Flask, TensorFlow, AWS, Kubernetes",
          "impact": (
              "Reduced cloud infrastructure operational costs by 34% while"
              " eliminating zero-downtime bottleneck events."
          ),
      },
      2: {
          "title": "Enterprise Data Lake & Analytics",
          "category": "Data Engineering",
          "desc": (
              "A unified, secure data pipeline framework enabling real-time"
              " ingestion, automated cleansing, and high-performance business"
              " intelligence reporting."
          ),
          "tech": "Apache Spark, Kafka, PostgreSQL, Docker",
          "impact": (
              "Accelerated analytical query turnaround times from hours to"
              " sub-second responses for 500+ concurrent enterprise users."
          ),
      },
      3: {
          "title": "Automated Compliance & Security Engine",
          "category": "Enterprise Security",
          "desc": (
              "A continuous security monitoring solution designed to scan"
              " microservices architecture and enforce strict regulatory and"
              " financial data standards automatically."
          ),
          "tech": "Node.js, Python, OAuth2, AWS IAM, Docker Security",
          "impact": (
              "Achieved 100% automated audit compliance readiness and cut"
              " security vulnerability remediation time by 75%."
          ),
      },
  }
  project = projects_data.get(project_id, projects_data[1])
  return render_template("project_detail.html", project=project)

CASE_STUDIES = {
    "custom-product-replacement": {
        "category": "CUSTOM PRODUCT REPLACEMENT",
        "title": "Replaced a licensed add-on with a native extension on the client's existing platform.",
        "metrics": [
            ("Team", "3 engineers"),
            ("Timeline", "[N] weeks"),
            ("Three-yr saving", "$[Y]")
        ],
        "full_description": "We successfully dismantled a costly third-party licensed add-on and engineered a bespoke, high-performance native extension directly onto the client's existing architecture. This eliminated ongoing licensing fees and streamlined core system response times by 40%."
    },
    "internal-portal-delivery": {
        "category": "NEW-BUILD INTERNAL PRODUCT",
        "title": "Delivered an internal portal originally scoped to a fifteen-person squad across two vendors.",
        "metrics": [
            ("Team", "5 engineers"),
            ("Timeline cut", "[N] months"),
            ("Handover", "Owned by client")
        ],
        "full_description": "By utilizing modern AI-native code orchestration and a lean, architect-led squad, we delivered an enterprise internal portal in record time. We unified workflows that were previously stalled across misaligned external vendor pipelines."
    },
    "stalled-program-rescue": {
        "category": "STALLED PROGRAM RESCUE",
        "title": "Took over a platform implementation that had stalled under a major SI.",
        "metrics": [
            ("Headcount", "½ of incumbent"),
            ("Backlog cut", "50% in one qtr"),
            ("Engagement", "Outcome-linked")
        ],
        "full_description": "Stepped in mid-stream to rescue a critical legacy migration that had gridlocked under a massive systems integrator. We streamlined the backlog, cut technical debt, and stabilized production deployment cycles within the first quarter."
    }
}


@app.route('/case-studies')
def case_studies():
    return render_template('case_studies.html', studies=CASE_STUDIES)

@app.route('/case-study/<study_id>')
def case_study_detail(study_id):
    study = CASE_STUDIES.get(study_id)
    if not study:
        abort(404)
    return render_template('case_study_detail.html', study=study, study_id=study_id)

if __name__ == "__main__":
  app.run(debug=True)
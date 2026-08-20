from http.server import HTTPServer, BaseHTTPRequestHandler

class PortfolioHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        html = """
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Gurpawan Singh | Cloud & DevOps</title>

            <style>
                * {
                    margin: 0;
                    padding: 0;
                    box-sizing: border-box;
                    font-family: Arial, sans-serif;
                }

                body {
                    background: #0f172a;
                    color: #e2e8f0;
                    line-height: 1.6;
                }

                header {
                    background: #020617;
                    padding: 20px 10%;
                    display: flex;
                    justify-content: space-between;
                    align-items: center;
                    border-bottom: 1px solid #1e293b;
                }

                header h2 {
                    color: #38bdf8;
                }

                nav a {
                    color: #cbd5e1;
                    text-decoration: none;
                    margin-left: 25px;
                }

                nav a:hover {
                    color: #38bdf8;
                }

                .hero {
                    min-height: 80vh;
                    display: flex;
                    flex-direction: column;
                    justify-content: center;
                    padding: 60px 10%;
                }

                .hero h1 {
                    font-size: 55px;
                    margin-bottom: 15px;
                }

                .hero h1 span {
                    color: #38bdf8;
                }

                .hero h3 {
                    color: #94a3b8;
                    font-size: 24px;
                    margin-bottom: 20px;
                }

                .hero p {
                    max-width: 650px;
                    color: #cbd5e1;
                    font-size: 18px;
                }

                .btn {
                    display: inline-block;
                    margin-top: 30px;
                    padding: 12px 25px;
                    background: #38bdf8;
                    color: #020617;
                    text-decoration: none;
                    border-radius: 6px;
                    font-weight: bold;
                }

                section {
                    padding: 70px 10%;
                }

                section h2 {
                    font-size: 35px;
                    margin-bottom: 30px;
                    color: #38bdf8;
                }

                .about p {
                    max-width: 800px;
                    color: #cbd5e1;
                    font-size: 17px;
                }

                .skills {
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
                    gap: 20px;
                }

                .skill {
                    background: #1e293b;
                    padding: 25px;
                    border-radius: 10px;
                    text-align: center;
                    border: 1px solid #334155;
                }

                .skill:hover {
                    border-color: #38bdf8;
                    transform: translateY(-4px);
                    transition: 0.3s;
                }

                .education {
                    background: #1e293b;
                    padding: 25px;
                    border-radius: 10px;
                    max-width: 700px;
                    border-left: 4px solid #38bdf8;
                }

                .education h3 {
                    color: white;
                    margin-bottom: 8px;
                }

                .education p {
                    color: #94a3b8;
                }

                footer {
                    text-align: center;
                    padding: 30px;
                    background: #020617;
                    color: #64748b;
                }

                @media (max-width: 700px) {
                    .hero h1 {
                        font-size: 40px;
                    }

                    nav {
                        display: none;
                    }
                }
            </style>
        </head>

        <body>

            <header>
                <h2>Gurpawan Singh</h2>

                <nav>
                    <a href="#about">About</a>
                    <a href="#skills">Skills</a>
                    <a href="#education">Education</a>
                </nav>
            </header>

            <section class="hero">
                <h1>Hello, I'm <span>Gurpawan Singh</span></h1>

                <h3>Aspiring Cloud & DevOps Professional</h3>

                <p>
                    I am from Nawanshahr, Punjab, and currently based in Chandigarh.
                    I have completed my Bachelor of Business Administration from
                    Chandigarh University and am currently building my technical
                    expertise in AWS and DevOps.
                </p>

                <a href="#about" class="btn">Explore My Profile</a>
            </section>

            <section id="about" class="about">
                <h2>About Me</h2>

                <p>
                    I am a motivated and career-focused professional with a background
                    in business administration and a growing specialization in cloud
                    computing and DevOps. My goal is to combine business knowledge
                    with modern cloud technologies to build reliable, scalable and
                    efficient solutions.
                </p>

                <p style="margin-top: 15px;">
                    I enjoy learning new technologies, working with cloud platforms,
                    exploring automation and continuously improving my technical
                    skills.
                </p>
            </section>

            <section id="skills">
                <h2>Technical Skills</h2>

                <div class="skills">

                    <div class="skill">
                        <h3>AWS</h3>
                        <p>Cloud Computing</p>
                    </div>

                    <div class="skill">
                        <h3>DevOps</h3>
                        <p>Automation & Deployment</p>
                    </div>

                    <div class="skill">
                        <h3>Linux</h3>
                        <p>System Administration</p>
                    </div>

                    <div class="skill">
                        <h3>Git & GitHub</h3>
                        <p>Version Control</p>
                    </div>

                    <div class="skill">
                        <h3>Python</h3>
                        <p>Programming & Automation</p>
                    </div>

                    <div class="skill">
                        <h3>Cloud Computing</h3>
                        <p>Infrastructure & Services</p>
                    </div>

                </div>
            </section>

            <section id="education">
                <h2>Education</h2>

                <div class="education">
                    <h3>Bachelor of Business Administration (BBA)</h3>
                    <p>Chandigarh University</p>
                    <p>Completed</p>
                </div>

                <br>

                <div class="education">
                    <h3>AWS & DevOps</h3>
                    <p>Currently pursuing technical training in Chandigarh</p>
                    <p>Focus: Cloud Computing, AWS, Linux, DevOps & Automation</p>
                </div>
            </section>

            <footer>
                <p>© 2026 Gurpawan Singh | Cloud & DevOps Enthusiast</p>
                <p>Nawanshahr, Punjab • Chandigarh, India</p>
            </footer>

        </body>
        </html>
        """

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))


server = HTTPServer(("localhost", 8000), PortfolioHandler)

print("Portfolio website running at http://localhost:8000")

server.serve_forever()
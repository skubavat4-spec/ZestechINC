from datetime import date
from django.core.management.base import BaseCommand
from core.models import BlogPost, CourseSubject, JobOpening, Service, TeamMember, Testimonial


class Command(BaseCommand):
    help = "Seeds initial Zestech Inc data (team, services, courses, placements, blog, testimonials)"

    def handle(self, *args, **options):
        team_data = [
            {
                "name": "Jayy Parmar",
                "role": "Founder & Owner",
                "bio": "Visionary technologist, educator, and entrepreneur leading Zestech Inc's mission to build scalable software and empower 25,000+ programmers.",
                "static_photo": "images/team/team-1.png",
                "email": "jayyparmar@zestechinc.com",
                "display_order": 1,
            },
            {
                "name": "Harsh Mehta",
                "role": "Lead Software Architect",
                "bio": "Specializes in enterprise .NET, cloud-native systems, and mentoring developers on clean architecture and scalable backend engineering.",
                "static_photo": "images/team/team-2.png",
                "email": "hr@zestechinc.com",
                "display_order": 2,
            },
            {
                "name": "Vishvjeet Sinh",
                "role": "Senior Programmer",
                "bio": "Full-stack developer passionate about Python, Java, database optimization, and building high-performance web & mobile applications.",
                "static_photo": "images/team/team-3.png",
                "email": "admin@zestechinc.com",
                "display_order": 3,
            },
            {
                "name": "Vipul Shingala",
                "role": "Digital Marketing Lead",
                "bio": "Drives brand growth, SEO, and digital ecosystems that connect businesses with audiences and turn ideas into favorite brands.",
                "static_photo": "images/team/team-4.png",
                "email": "hr@zestechinc.com",
                "display_order": 4,
            },
        ]
        for item in team_data:
            TeamMember.objects.update_or_create(
                display_order=item["display_order"],
                defaults=item,
            )

        services_data = [
            {
                "title": "Mobile Apps",
                "slug": "application-development",
                "tagline": "Native Android, iOS & Cross-Platform Mobile Experiences",
                "description": "We craft intuitive, high-speed mobile applications tailored to your business goals—from consumer apps to enterprise mobility solutions with seamless UI/UX.",
                "icon": "smartphone",
                "highlights": "Android & iOS Native Development\nCross-Platform Flutter & React Native\nAPI & Cloud Backend Integration\nApp Store & Play Store Deployment",
                "display_order": 1,
            },
            {
                "title": "Software Development",
                "slug": "software-development",
                "tagline": "Custom Enterprise Software, Cloud & Legacy Modernization",
                "description": "End-to-end custom software engineering, legacy system revamping, IoT integration, and scalable architecture built with modern engineering standards.",
                "icon": "cpu",
                "highlights": "Custom ERP & Business Automation\nLegacy System Modernization\nCloud & API Microservices\nQA Testing & Ongoing Maintenance",
                "display_order": 2,
            },
            {
                "title": "Web Development & Design",
                "slug": "web-development",
                "tagline": "Modern Responsive Websites, Web Apps & E-Commerce",
                "description": "Beautifully engineered, conversion-focused websites and full-stack web applications that turn visitors into loyal customers.",
                "icon": "globe",
                "highlights": "Responsive UI/UX Design Systems\nE-Commerce & Payment Integrations\nSEO-Optimized Fast Architecture\nDjango, .NET & Modern Frontend Stacks",
                "display_order": 3,
            },
            {
                "title": "Hire Remote Developer",
                "slug": "hire-remote-developer",
                "tagline": "Dedicated Remote Tech Talent & Scalable Teams",
                "description": "Scale your engineering capacity instantly with vetted remote developers, QA engineers, and UI/UX designers integrated directly into your workflow.",
                "icon": "users",
                "highlights": "Pre-Vetted Full-Stack & Mobile Talent\nFlexible Engagement Models\nDirect Communication & Agile Sprints\nZero Overhead IT Staffing",
                "display_order": 4,
            },
        ]
        for item in services_data:
            Service.objects.update_or_create(slug=item["slug"], defaults=item)

        courses_data = [
            ("dotnet", "Microsoft .NET Mastery", "Intermediate", "10 Weeks", "Build enterprise web and desktop software with the .NET ecosystem.", "ASP.Net, C#.Net, VB.Net, ADO.Net, MVC Architecture"),
            ("database", "Database & SQL Engineering", "Beginner to Advanced", "8 Weeks", "Design normalized schemas, write fast queries, and manage production databases.", "DBMS, Advance DBMS, SQL Server, MySQL, Stored Procedures"),
            ("java", "Core & Advanced Java", "Beginner to Pro", "12 Weeks", "Master object-oriented programming and enterprise Java development.", "Core Java, Advanced Java, JDBC, Servlets, Spring Basics"),
            ("programming", "C, C++ & XML Foundations", "Beginner", "8 Weeks", "Build rock-solid programming logic, memory understanding, and structured data skills.", "C Programming, C++ OOP, Data Structures, XML"),
            ("aiml", "Artificial Intelligence & Machine Learning", "Intermediate", "12 Weeks", "Learn Python data science, supervised/unsupervised ML, and real-world AI projects.", "Python, NumPy, Pandas, Machine Learning, Neural Networks"),
            ("academic", "11th & 12th Science / Commerce", "Board Prep", "Academic Year", "Focused coaching for ICSE, CBSE, and GSEB students in Computer Science & core subjects.", "11th Science & Commerce, 12th Science & Commerce, ICSE, CBSE, GSEB"),
            ("business", "Business & Interview Readiness", "All Levels", "6 Weeks", "Practical workshops on IT, Finance, Technology, Entrepreneurship & Interview Facing Techniques.", "IT & Finance, Entrepreneurship, Interview Techniques, Resume & Mock Interviews"),
        ]
        for cat, title, level, dur, desc, topics in courses_data:
            CourseSubject.objects.update_or_create(
                title=title,
                defaults={
                    "category": cat,
                    "level": level,
                    "duration": dur,
                    "description": desc,
                    "topics": topics,
                },
            )

        jobs_data = [
            {
                "title": "Python / Django Developer",
                "company": "Zestech Inc",
                "location": "Rajkot, Gujarat (Hybrid)",
                "job_type": "Full-Time",
                "experience": "1-3 Years",
                "skills": "Python, Django, PostgreSQL, REST APIs, HTML/CSS",
                "description": "Build modern web applications and client platforms with our core engineering team.",
                "is_placement_tieup": False,
            },
            {
                "title": "Mobile App Developer (Flutter / Android)",
                "company": "Zestech Inc",
                "location": "Rajkot / Remote",
                "job_type": "Full-Time",
                "experience": "1-2 Years",
                "skills": "Flutter, Dart, Android, Firebase, REST API",
                "description": "Develop cross-platform mobile apps for our growing client portfolio.",
                "is_placement_tieup": False,
            },
            {
                "title": "Software & Coding Instructor",
                "company": "Zestech Inc Academy",
                "location": "Rajkot, Gujarat",
                "job_type": "Full-Time / Part-Time",
                "experience": "1-4 Years",
                "skills": "Java, .NET, Python, C++, Mentoring",
                "description": "Mentor students in programming languages, project building, and interview preparation.",
                "is_placement_tieup": False,
            },
            {
                "title": "Junior .NET & SQL Developer",
                "company": "Orange Exim Pvt. Ltd.",
                "location": "Rajkot, Gujarat",
                "job_type": "Placement Drive",
                "experience": "0-2 Years",
                "skills": "C#.Net, ASP.Net, SQL Server",
                "description": "Campus & academy placement opportunity through Zestech Inc corporate tie-up.",
                "is_placement_tieup": True,
            },
            {
                "title": "Full-Stack Web Developer",
                "company": "Anish Infotech Pvt. Ltd.",
                "location": "Ahmedabad / Rajkot",
                "job_type": "Placement Drive",
                "experience": "0-2 Years",
                "skills": "HTML, CSS, JavaScript, Python, MySQL",
                "description": "Placement opportunity for Zestech Inc trained developers.",
                "is_placement_tieup": True,
            },
        ]
        for job in jobs_data:
            JobOpening.objects.update_or_create(
                title=job["title"],
                company=job["company"],
                defaults=job,
            )

        blogs_data = [
            {
                "title": "Modernizing Your Business Website for 2026 Growth",
                "slug": "modernizing-business-website-growth",
                "category": "Web Engineering",
                "author": "Jayy Parmar",
                "published_date": date(2026, 11, 15),
                "summary": "When your company needs a new website or wants to upgrade an outdated webpage, modern architecture, speed, and clear UX make all the difference.",
                "content": "A modern digital presence is more than a static brochure. At Zestech Inc, we combine responsive design, fast server-side rendering, and clean API integrations to craft connected ecosystems that grow businesses and build enduring relationships between brands and humans.",
            },
            {
                "title": "Why Consistent Coding Practice Beats Passive Tutorials",
                "slug": "consistent-coding-practice-beats-tutorials",
                "category": "Programming Community",
                "author": "Harsh Mehta",
                "published_date": date(2026, 10, 28),
                "summary": "How peer benchmarking, real-world projects, and structured problem-solving help aspiring developers crack top tech interviews.",
                "content": "Over 25,000 learners have joined the Zestech Inc community to practice algorithms, build real software, and benchmark their skills against peers. Consistent hands-on practice turns theoretical knowledge into production confidence.",
            },
            {
                "title": "Scaling Remote Engineering Teams Without Overhead",
                "slug": "scaling-remote-engineering-teams",
                "category": "Remote Staffing",
                "author": "Vipul Shingala",
                "published_date": date(2026, 9, 19),
                "summary": "Discover how startups and enterprises accelerate product delivery by hiring vetted remote developers through Zestech Inc.",
                "content": "Finding reliable engineering talent takes time. Our remote developer program connects businesses with pre-vetted specialists in Python, .NET, Java, Mobile Apps, and UI/UX so you can ship faster from day one.",
            },
        ]
        for post in blogs_data:
            BlogPost.objects.update_or_create(slug=post["slug"], defaults=post)

        testimonials_data = [
            {
                "client_name": "Director",
                "company": "Orange Exim Pvt. Ltd.",
                "quote": "Zestech Inc delivered a reliable software ecosystem and helped us scale our technical operations with confidence.",
                "rating": 5,
            },
            {
                "client_name": "Management Team",
                "company": "Anish Infotech Pvt. Ltd.",
                "quote": "Their engineering clarity, communication, and remote developer support made our project delivery seamless.",
                "rating": 5,
            },
            {
                "client_name": "Founder",
                "company": "JD's EYE Care",
                "quote": "Clean design, responsive support, and a team that genuinely understands business needs.",
                "rating": 5,
            },
            {
                "client_name": "Operations Head",
                "company": "MR Enterprise",
                "quote": "From web modernization to ongoing tech consulting, Zestech Inc has been a trusted partner.",
                "rating": 5,
            },
        ]
        for t in testimonials_data:
            Testimonial.objects.update_or_create(company=t["company"], defaults=t)

        self.stdout.write(self.style.SUCCESS("Seeded Zestech Inc data successfully!"))

from datetime import date
from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from core.models import BlogPost, CourseSubject, JobOpening, Service, SiteSettings, TeamMember, Testimonial


class Command(BaseCommand):
    help = "Seeds authentic Zestech Inc data (no school 11th/12th, no invented dummy content)"

    def handle(self, *args, **options):
        SiteSettings.objects.get_or_create(pk=1)
        admin_user, _ = User.objects.get_or_create(
            username="Jayy Parmar",
            defaults={"email": "jayyparmar@zestechinc.com", "is_staff": True, "is_superuser": True},
        )
        admin_user.email = "jayyparmar@zestechinc.com"
        admin_user.is_staff = True
        admin_user.is_superuser = True
        admin_user.set_password("zestech-inc@2026")
        admin_user.save()
        # Remove any school/board classes
        CourseSubject.objects.filter(category="academic").delete()

        team_data = [
            {
                "name": "Jayy Parmar",
                "role": "Owner",
                "bio": "Founder of Zestech Inc — leading software development, IT consulting, and mentoring programmers worldwide.",
                "static_photo": "images/team/team-1.png",
                "email": "jayyparmar@zestechinc.com",
                "display_order": 1,
            },
            {
                "name": "Harsh Mehta",
                "role": "Software Engineer",
                "bio": "Core member of Zestech Inc delivering scalable software solutions and technical guidance.",
                "static_photo": "images/team/team-2.png",
                "email": "hr@zestechinc.com",
                "display_order": 2,
            },
            {
                "name": "Vishvjeet Sinh",
                "role": "Programmer",
                "bio": "Full-stack programmer building custom web, mobile, and database-driven applications.",
                "static_photo": "images/team/team-3.png",
                "email": "admin@zestechinc.com",
                "display_order": 3,
            },
            {
                "name": "Vipul Shingala",
                "role": "Digital Marketing",
                "bio": "Digital marketing specialist helping brands grow their online presence and reach.",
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
                "title": "Application Development",
                "slug": "application-development",
                "tagline": "Mobile App Development, Web Apps & UI/UX Design",
                "description": (
                    "At Zestechinc, we are your trusted partner for crafting innovative and tailored application "
                    "solutions to help your business thrive in the digital age. Whether you're a startup looking to "
                    "make your mark or an established enterprise aiming to enhance your digital presence, our "
                    "comprehensive application development services have got you covered."
                ),
                "icon": "smartphone",
                "highlights": (
                    "Mobile App Development (Android, iOS & Cross-Platform)\n"
                    "Web App Development, E-commerce Solutions & PWAs\n"
                    "UI/UX Design, Wireframing & Prototyping\n"
                    "Application Maintenance, Updates & Performance Optimization"
                ),
                "display_order": 1,
            },
            {
                "title": "Web Development",
                "slug": "web-development",
                "tagline": "Elevate Your Online Presence with Zestechinc's Professional Web Development",
                "description": (
                    "A well-designed website not only captures the attention of potential customers but also builds "
                    "credibility and trust. We are a team of experienced web developers dedicated to turning your ideas "
                    "into beautifully functional websites that deliver outstanding user experiences."
                ),
                "icon": "globe",
                "highlights": (
                    "Custom Responsive Web Design & Development\n"
                    "Scalable Solutions Built to Adapt as Your Business Grows\n"
                    "E-Commerce & Business Portals\n"
                    "Ongoing Support & Maintenance"
                ),
                "display_order": 2,
            },
            {
                "title": "Software Development",
                "slug": "software-development",
                "tagline": "Tailored Software Solutions to Solve Your Unique Challenges",
                "description": (
                    "At Zestechinc, we adopt a holistic approach to software development encompassing strategy, design, "
                    "development, and ongoing support—building tailored software solutions that drive your business forward."
                ),
                "icon": "cpu",
                "highlights": (
                    "Custom Software Engineering\n"
                    "Enterprise & Legacy System Modernization\n"
                    "Database Architecture & API Integration\n"
                    "Quality Assurance & Long-Term Support"
                ),
                "display_order": 3,
            },
            {
                "title": "Hire Remote Developer",
                "slug": "hire-remote-developer",
                "tagline": "Unlocking the Power of Remote Talent",
                "description": (
                    "At Zestechinc, we offer a comprehensive suite of Remote Development Services to help your business "
                    "thrive. Gain access to a diverse and skilled talent pool, save on overhead costs, and scale seamlessly."
                ),
                "icon": "users",
                "highlights": (
                    "Access to Global Talent Pool & Cost-Efficiency\n"
                    "Web, Mobile (iOS/Android), UI/UX, Cloud, AI/ML & Blockchain\n"
                    "DevOps, Automation & E-Commerce Solutions\n"
                    "Streamlined Communication & Rigorous QA"
                ),
                "display_order": 4,
            },
        ]
        for item in services_data:
            Service.objects.update_or_create(slug=item["slug"], defaults=item)

        courses_data = [
            ("dotnet", "Microsoft .NET", "Professional", "10 Weeks", "Comprehensive training in the Microsoft .NET framework for enterprise and web software.", "ASP.Net, C#.Net, VB.Net, ADO.Net"),
            ("database", "Database Management Systems", "Beginner to Advanced", "8 Weeks", "Complete database design, querying, and administration across SQL Server and MySQL.", "Database Management System, Advance DBMS, SQL Server, MySQL"),
            ("java", "Java (Core & Advanced)", "Beginner to Pro", "12 Weeks", "Master object-oriented programming, JSP, JDBC, and enterprise Java applications.", "Core Java, Advanced Java, JSP & JDBC"),
            ("programming", "C, C++ & XML Programming", "Foundation", "8 Weeks", "Strong programming fundamentals, pointers, linked lists, OOP concepts, and XML.", "C (Computer Programming), C++ (Object Oriented Programming), XML"),
            ("aiml", "Artificial Intelligence & Machine Learning", "Intermediate", "12 Weeks", "Practical AI and Machine Learning foundations with Python programming.", "Artificial Intelligence, Machine Learning, Python Programming"),
            ("business", "Business Courses", "All Levels", "6 Weeks", "Career-focused training covering essential technology, business, and interview skills.", "IT, Finance, Interview Facing Techniques, Technology, Entrepreneurship"),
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

        # Clean up any old school/dummy job openings and keep authentic Zestech Inc roles
        JobOpening.objects.all().delete()
        jobs_data = [
            {
                "title": "Software & Web Developer",
                "company": "Zestech Inc",
                "location": "Rajkot, Gujarat / Remote",
                "job_type": "Full-Time",
                "experience": "0-3 Years",
                "skills": "Python, .NET, Java, Web Development, SQL",
                "description": "Work with our engineering team on web, mobile, and custom software projects.",
                "is_placement_tieup": False,
            },
            {
                "title": "Mobile Application Developer",
                "company": "Zestech Inc",
                "location": "Rajkot, Gujarat / Remote",
                "job_type": "Full-Time",
                "experience": "1-3 Years",
                "skills": "Android, iOS, Cross-Platform, UI/UX",
                "description": "Build and maintain native and cross-platform mobile applications for clients.",
                "is_placement_tieup": False,
            },
            {
                "title": "Remote Developer Talent Pool",
                "company": "Zestech Inc",
                "location": "Remote",
                "job_type": "Remote / Contract",
                "experience": "1-5 Years",
                "skills": "Web, Mobile, Cloud, AI/ML, DevOps, QA",
                "description": "Join Zestech Inc's remote engineering network serving global clients.",
                "is_placement_tieup": False,
            },
        ]
        for job in jobs_data:
            JobOpening.objects.create(**job)

        BlogPost.objects.all().delete()
        blogs_data = [
            {
                "title": "Grow Your Business",
                "slug": "grow-your-business",
                "category": "Latest News",
                "author": "zestechinc",
                "published_date": date(2017, 2, 21),
                "summary": "When you need your company to have a new website or if you venture on updating your old webpage with a new look and functionality.",
                "content": (
                    "When you need your company to have a new website or if you venture on updating your old webpage "
                    "with a new look and functionality, Zestech Inc helps craft connected digital ecosystems that grow "
                    "businesses and build enduring relationships between brands and humans."
                ),
            },
        ]
        for post in blogs_data:
            BlogPost.objects.create(**post)

        testimonials_data = [
            {
                "client_name": "Client Partner",
                "company": "Orange Exim Pvt. Ltd.",
                "quote": "No matter what issue or questions pops up, you are always there to assist me. Thank you so much for your excellent assistance and great customer support through years.",
                "rating": 5,
            },
            {
                "client_name": "Client Partner",
                "company": "Anish Infotech Pvt. Ltd.",
                "quote": "No matter what issue or questions pops up, you are always there to assist me. Thank you so much for your excellent assistance and great customer support through years.",
                "rating": 5,
            },
            {
                "client_name": "Client Partner",
                "company": "JD's EYE Care",
                "quote": "Reliable digital solutions and responsive support tailored to our organization's needs.",
                "rating": 5,
            },
            {
                "client_name": "Client Partner",
                "company": "MR Enterprise",
                "quote": "Trusted software and web development partner delivering consistent quality.",
                "rating": 5,
            },
        ]
        for t in testimonials_data:
            Testimonial.objects.update_or_create(company=t["company"], defaults=t)

        self.stdout.write(self.style.SUCCESS("Seeded authentic Zestech Inc data successfully!"))

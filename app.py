from pathlib import Path
from nicegui import ui, app

BASE_DIR = Path(__file__).resolve().parent

app.add_static_files(
    '/assets', str(BASE_DIR / 'assets')
)

ui.dark_mode().enable()

ui.colors(
    primary='#9333EA',
    secondary='#A855F7',
    accent='#C084FC'
)

ui.add_css('''
body {
    background: #09070F !important;
    color: white;
}

.hero {
    background: linear-gradient(
        135deg, #09070F, #251039, #09070F
    );
    border: 1px solid #633399;
    border-radius: 25px;
    padding: 40px;
}

.profile-photo {
    width: 230px;
    height: 230px;
    object-fit: cover;
    border-radius: 50%;
    border: 4px solid #A855F7;
    animation: glow 3s infinite alternate;
}

@keyframes glow {
    from {
        box-shadow: 0 0 15px #9333EA;
    }
    to {
        box-shadow: 0 0 40px #C084FC;
    }
}

.project-card {
    background: #171020 !important;
    border: 1px solid #583080;
    border-radius: 18px;
    transition: 0.3s;
}

.project-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 0 25px #9333EA66;
    border-color: #C084FC;
}

.skill-card {
    background: #1B1029 !important;
    border: 1px solid #492566;
    border-radius: 12px;
    transition: 0.3s;
}

.skill-card:hover {
    background: #351650 !important;
    transform: scale(1.05);
}

.purple-text {
    color: #C084FC !important;
}

html {
    scroll-behavior: smooth;
}
''')

GITHUB = 'https://github.com/Srijaysri021'

# NAVIGATION BAR

with ui.header().style(
    'background: #100B19;'
    'border-bottom: 1px solid #583080;'
).classes('items-center justify-between'):

    ui.label('SRIDHAR.DEV').classes(
        'text-2xl font-bold purple-text'
    )

    with ui.row().classes('items-center gap-4'):
        ui.link('Home', '#home')
        ui.link('Skills', '#skills')
        ui.link('Projects', '#projects')
        ui.link('Contact', '#contact')

# MAIN CONTENT

with ui.column().classes(
    'w-full max-w-6xl mx-auto p-4 gap-10'
):

    # HERO SECTION

    with ui.row().classes(
        'hero w-full items-center justify-between'
    ).props('id=home'):

        with ui.column().classes('gap-4'):

            ui.label(
                'WELCOME TO MY PORTFOLIO'
            ).classes(
                'purple-text text-sm font-bold'
            )

            ui.label("I'm SRIDHAR").classes(
                'text-5xl font-bold'
            )

            ui.label(
                'Aspiring Python Developer'
            ).classes(
                'text-2xl purple-text'
            )

            ui.label(
                'Generative AI & Data Analytics Learner'
            ).classes('text-lg text-gray-300')

            ui.label(
                'Code. Learn. Build. Innovate.'
            ).classes('text-gray-400')

            with ui.row().classes('gap-3'):

                ui.button(
                    'View Projects',
                    icon='code',
                    on_click=lambda:
                    ui.navigate.to('#projects')
                )

                ui.button(
                    'GitHub Profile',
                    icon='open_in_new',
                    on_click=lambda:
                    ui.navigate.to(
                        GITHUB, new_tab=True
                    )
                ).props('outline')

        ui.element('img').props(
            'src="/assets/Profile%20Photo.jpeg" '
            'alt="Sridhar profile photo"'
        ).classes('profile-photo')

    # ABOUT ME

    ui.label('01 / ABOUT ME').classes(
        'text-2xl font-bold purple-text'
    )

    ui.label(
        'I am an aspiring Python developer '
        'with an interest in Generative AI, '
        'data analytics and software development. '
        'I enjoy building practical applications '
        'and continuously improving my technical skills.'
    ).classes('text-lg text-gray-300')

    # TECHNICAL SKILLS

    ui.label('02 / TECHNICAL SKILLS').classes(
        'text-2xl font-bold purple-text'
    ).props('id=skills')

    skills = [
        ('Python', 'code'),
        ('MySQL', 'storage'),
        ('Generative AI', 'psychology'),
        ('Git', 'account_tree'),
        ('GitHub', 'terminal'),
        ('VS Code', 'computer'),
        ('Power BI', 'bar_chart'),
        ('Tableau', 'analytics'),
        ('Excel', 'table_chart'),
        ('LM Studio', 'smart_toy')
    ]

    skill_details = {
        'Python': 'Python programming, application development, NiceGUI and Streamlit.',
        'MySQL': 'Learning SQL queries and relational database management.',
        'Generative AI': 'RAG applications, LLMs and AI-powered document research.',
        'Git': 'Version control and source code management.',
        'GitHub': 'Project repositories, documentation and code sharing.',
        'VS Code': 'Python development, debugging and project management.',
        'Power BI': 'Interactive dashboards and retail sales analysis.',
        'Tableau': 'Learning data visualization and business analytics.',
        'Excel': 'Learning data analysis, formulas and reporting.',
        'LM Studio': 'Exploring local LLMs and Generative AI applications.'
    }

    def show_skill(name, icon):
        with ui.dialog() as dialog:
            with ui.card().classes(
                'w-96 max-w-full items-center p-6'
            ).style(
                'background: #151020; '
                'color: white; '
                'border: 1px solid #8b5cf6;'
            ):
                ui.icon(icon).classes(
                    'text-5xl purple-text'
                )

                ui.label(name).classes(
                    'text-2xl font-bold purple-text'
                )

                ui.label(
                    skill_details[name]
                ).classes('text-center text-gray-300')

                ui.button(
                    'CLOSE',
                    on_click=dialog.close
                ).props('outline color=purple')

        dialog.open()

    with ui.row().classes('w-full gap-4'):

        for name, icon in skills:

            with ui.card().classes(
                'skill-card w-36 items-center p-5 cursor-pointer'
            ).on(
                'click',
                lambda e, n=name, i=icon: show_skill(n, i)
            ):

                ui.icon(icon).classes(
                    'text-4xl purple-text'
                )

                ui.label(name).classes(
                    'font-bold'
                )

    # FEATURED PROJECTS

    ui.label('03 / FEATURED PROJECTS').classes(
        'text-2xl font-bold purple-text'
    ).props('id=projects')

    projects = [
        (
            'ULTRON RAG AI',
            'AI-powered document research application',
            'smart_toy',
            'Completed'
        ),
        (
            'Retail Sales Analysis',
            'Interactive Power BI dashboard',
            'bar_chart',
            'Completed'
        ),
        (
            'Developer Portfolio',
            'Professional Python portfolio website',
            'language',
            'Completed'
        ),
        (
            'SRIDHAR WEATHER',
            'Real-time weather Intelligence Dashboard',
            'cloud',
            'Completed'
        ),
        (
             'Tableau Sales Dashboard',
             'Interactive sales and business analytics dashboard',
             'bar_chart',
             'Completed'
        ),
        (
             'AI Resume Analyzer',
             'Intelligent resume analysis and skill matching system',
             'description',
             'Completed'
),
        ( 
            'To-Do App',
            'Personal task management application',
            'checklist',
            'Completed'
        ),
        (
            'Expense Tracker',
            'Income and expense management',
            'payments',
            'Completed'
        ),
        (
            'Quiz Game',
            'Interactive Python quiz application',
            'quiz',
            'Upcoming'
        ),
        (
            'URL Shortener',
            'Python URL shortening service',
            'link',
            'Upcoming'
        ),
        (
            'Full-Stack Application',
            'User login and dashboard system',
            'lock',
            'Upcoming'
        )
    ]

    with ui.row().classes('w-full gap-5'):

        for name, desc, icon, status in projects:

            with ui.card().classes(
                'project-card w-80 p-6 gap-3'
            ):

                ui.icon(icon).classes(
                    'text-5xl purple-text'
                )

                ui.label(name).classes(
                    'text-xl font-bold'
                )

                ui.label(desc).classes(
                    'text-gray-400'
                )

                color = {
                    'completed': 'green',
                    'in_progress': 'orange',
                    'upcoming': 'purple'
                }[status.strip().lower()]

                ui.badge(status, color=color)

                project_links = {
                    'ULTRON RAG AI': 'https://github.com/Srijaysri021/ULTRON-Project',
                    'Retail Sales Analysis': 'https://github.com/Srijaysri021/Retail-Sales-Analysis',
                    'Developer Portfolio': 'https://github.com/Srijaysri021/SRIDHAR-PORTFOLIO',
                    'SRIDHAR WEATHER': 'https://github.com/Srijaysri021/SRIDHAR-WEATHER',
                    'Tableau Sales Dashboard': 'https://github.com/Srijaysri021/Tableau-Sales-Dashboard',
                    'To-Do App': 'https://sridhar-todo.onrender.com',
                    'Expense Tracker': 'https://github.com/Srijaysri021/EXPENSE-TRACKER',
                    'AI Resume Analyzer': 'https://github.com/Srijaysri021/AI-Resume-Analyzer'
                }

                if name in project_links:
                    ui.button(
                        'VIEW PROJECT',
                        icon='open_in_new',
                        on_click=lambda url=project_links[name]: ui.navigate.to(
                            url, new_tab=True
                        )
                    ).props('outline').classes('w-full')
                else:
                    ui.button(
                        'COMING SOON',
                        icon='schedule'
                    ).props('outline disable').classes('w-full')

               
                            
    # CONTACT SECTION

    ui.label('04 / CONNECT WITH ME').classes(
        'text-2xl font-bold purple-text'
    ).props('id=contact')

    with ui.card().classes(
        'project-card w-full items-center p-8'
    ):

        ui.label(
            "Let's Connect & Build Together"
        ).classes('text-2xl font-bold')

        ui.label(
            'Open to learning, collaboration '
            'and entry-level IT opportunities.'
        ).classes('text-gray-400')

        ui.button(
            'Visit My GitHub',
            icon='open_in_new',
            on_click=lambda:
            ui.navigate.to(GITHUB, new_tab=True)
        )
        ui.button(
            'Connect on LinkedIn',
            icon='person_add',
            on_click=lambda:
            ui.navigate.to(
                'https://linkedin.com/in/sridhar021/',
                new_tab=True
            )
        ).props('outline')
        ui.button(
            'Email Me',
            icon='mail',
            on_click=lambda: ui.navigate.to(
                'mailto:srijay021@gmail.com'
            )
        ).props('outline')
    ui.separator()

    ui.label(
        '© 2026 SRIDHAR | Designed & Built with Python'
    ).classes(
        'w-full text-center text-gray-400'
    )

# RUN APPLICATION

import os

ui.run(
    title='SRIDHAR | Developer Portfolio',
    host='0.0.0.0',
    port=int(os.environ.get('PORT', 8081)),
    reload=False,
    show=False
)
---
title: About
type: landing

sections:
  - block: markdown
    id: mission
    content:
      title: About the club
      text: |
        Chromatin research in New York is spread across a lot of institutions that had little routine contact with each other. Two labs a few miles apart could work on the same question for years without either one knowing.

        The **NYC Chromatin Club** was founded in 2020 to fix that. It began as a virtual seminar series when the pandemic closed the campuses, and grew into a city-wide community with an annual symposium, a Slack forum, and a mailing list carrying seminar announcements from every participating institution.

        Most of the speaking slots go to **early-career scientists**. Graduate students, postdocs, and new investigators get the podium, and the symposium program is built from submitted abstracts rather than an invitation list. There is no membership application, and no requirement beyond working on chromatin somewhere in the New York area.
    design:
      spacing:
        padding: ['3rem', '0', '1rem', '0']

  - block: markdown
    id: institutions
    content:
      title: Participating institutions
      text: |
        The organizing committee is drawn from across the city's research institutions. Anyone at these — or at any other New York–area institution — is welcome to take part.

        <ul class="ncc-institutions ncc-wide">
          <li><a href="https://einsteinmed.edu/">Albert Einstein College of Medicine</a></li>
          <li><a href="https://www.ccny.cuny.edu/">The City College of New York</a></li>
          <li><a href="https://www.columbia.edu/">Columbia University</a></li>
          <li><a href="https://hunter.cuny.edu/">Hunter College</a></li>
          <li><a href="https://icahn.mssm.edu/">Icahn School of Medicine at Mount Sinai</a></li>
          <li><a href="https://www.mskcc.org/">Memorial Sloan Kettering Cancer Center</a></li>
          <li><a href="https://www.nygenome.org/">New York Genome Center</a></li>
          <li><a href="https://med.nyu.edu/">NYU Grossman School of Medicine</a></li>
          <li><a href="https://www.rockefeller.edu/">The Rockefeller University</a></li>
          <li><a href="https://weill.cornell.edu/">Weill Cornell Medicine</a></li>
        </ul>
    design:
      css_class: "bg-gray-50 dark:bg-gray-900"
      spacing:
        padding: ['2.5rem', '0', '2.5rem', '0']

  - block: team-showcase
    id: organizing-committee
    content:
      title: Organizing committee
      subtitle: ''
      text: 'The committee sets the symposium program, rotates the host campus, and keeps the mailing list and Slack running. It is an all-volunteer group.'
      user_groups:
        - Organizing Committee
      sort_by: 'name_family'
      sort_ascending: true
    design:
      show_role: false
      show_organizations: true
      show_interests: true
      max_interests: 3
      show_social: true
      max_columns: 4
      align: center
      spacing:
        padding: ['2.5rem', '0', '2.5rem', '0']

  - block: faq
    id: faq
    content:
      title: FAQ
      subtitle: ''
      items:
        - question: Who can join?
          answer: Anyone working on chromatin, epigenetics, or nuclear biology at a New York–area institution — faculty, postdocs, graduate students, staff scientists, technicians, and undergraduates. There is no application.
        - question: Do I have to be at one of the listed institutions?
          answer: No. The organizing committee is drawn from a handful of institutions, but the club is open to the whole New York area. If you are nearby and you work on chromatin, you are in scope.
        - question: How do I get a talk at the symposium?
          answer: Submit an abstract. Talks and posters are selected from submitted abstracts, with priority given to early-career scientists — there is no separate nomination process, and established investigators are not given automatic slots.
        - question: Does it cost anything?
          answer: The mailing list and the Slack forum are free. Every symposium so far has been free to attend, paid for by the host institution and by sponsors; the cost of a future meeting is announced with the meeting.
        - question: Can I attend remotely?
          answer: Seminar announcements on the mailing list include Zoom links where the host provides them. The annual symposium is an in-person event — the poster session and the hallway conversation are most of the point.
        - question: How can my company sponsor the symposium?
          answer: Sponsorship helps cover the venue, catering, and the poster session. Get in touch through the [Join](/join/) page and the committee will send the current sponsorship options.
    design:
      css_class: "bg-gray-50 dark:bg-gray-900"
      spacing:
        padding: ['2.5rem', '0', '3rem', '0']

  # About is a single page with no dropdown, so the two pages that used to
  # sit under it in the navbar are linked from here instead. Without this
  # they are reachable only from the footer.
  - block: markdown
    id: more
    content:
      text: |
        More about the club: [how it started](/history/) &middot; [code of conduct](/code-of-conduct/)
    design:
      spacing:
        padding: ['2rem', '0', '3rem', '0']
---

"""
Management command to load demo data with Indian context
Run: python manage.py load_demo_data
"""
from django.core.management.base import BaseCommand
from evaluator.models import Rubric, Assignment, Submission, ReferenceDataset


class Command(BaseCommand):
    help = 'Load demo data with Indian context for testing'

    def handle(self, *args, **kwargs):
        self.stdout.write('Loading demo data...')

        # Clear existing data
        Submission.objects.all().delete()
        ReferenceDataset.objects.all().delete()
        Assignment.objects.all().delete()
        Rubric.objects.all().delete()

        # Create Rubrics
        essay_rubric = Rubric.objects.create(
            name="Essay Writing Rubric (CBSE Pattern)",
            criteria={
                "Content & Knowledge": 30,
                "Organization & Structure": 20,
                "Language & Grammar": 20,
                "Creativity & Originality": 15,
                "Relevance to Topic": 15
            }
        )

        project_rubric = Rubric.objects.create(
            name="Project Work Rubric",
            criteria={
                "Research & Depth": 35,
                "Presentation": 25,
                "Originality": 20,
                "Completeness": 20
            }
        )

        report_rubric = Rubric.objects.create(
            name="Science Report Rubric",
            criteria={
                "Scientific Accuracy": 30,
                "Methodology": 25,
                "Analysis & Conclusion": 25,
                "Presentation": 20
            }
        )

        self.stdout.write('[OK] Created 3 rubrics')

        # Create Assignments with Indian context

        # Assignment 1: Indian History
        assignment1 = Assignment.objects.create(
            title="The Impact of Freedom Movement on Modern India",
            description="Write an essay discussing how India's freedom movement (1857-1947) has shaped modern Indian society, politics, and culture. Include references to key leaders like Mahatma Gandhi, Jawaharlal Nehru, Subhas Chandra Bose, and major events like the Non-Cooperation Movement, Civil Disobedience Movement, and Quit India Movement.",
            rubric=essay_rubric,
            reference_text="""The Indian independence movement was a series of historic events with the ultimate aim of ending British rule in India. The movement lasted from 1857 to 1947. The first organized movement was in 1857 known as the Indian Rebellion of 1857. The movement culminated in the Partition of India and the creation of Pakistan on August 14, 1947, and the independence of India on August 15, 1947."""
        )

        # Assignment 2: Environmental Science (Indian context)
        assignment2 = Assignment.objects.create(
            title="Air Pollution in Delhi: Causes and Solutions",
            description="Prepare a detailed report on the air pollution crisis in Delhi-NCR region. Analyze the causes including vehicular emissions, crop stubble burning in Punjab and Haryana, industrial pollution, and construction activities. Suggest practical solutions based on government initiatives like the Graded Response Action Plan (GRAP).",
            rubric=report_rubric,
            reference_text="""Delhi's air quality deteriorates every winter due to a combination of factors including stubble burning in agricultural fields of neighboring states, vehicular emissions, industrial pollution, and weather conditions. The AQI often crosses the 500 mark, falling in the 'severe' category. The Graded Response Action Plan (GRAP) is implemented by the government to combat pollution."""
        )

        # Assignment 3: Indian Economy
        assignment3 = Assignment.objects.create(
            title="Digital India: Transforming the Indian Economy",
            description="Write an essay on how the Digital India initiative has transformed various sectors of the Indian economy. Discuss UPI payments, digital literacy, Aadhaar integration, and the growth of startups in Bengaluru, Hyderabad, and other tech hubs. Include the impact of COVID-19 on digital adoption.",
            rubric=essay_rubric,
            reference_text="""Digital India is a flagship programme of the Government of India with a vision to transform India into a digitally empowered society and knowledge economy. Launched on July 1, 2015, it has enabled digital payments through UPI, direct benefit transfers, and improved digital infrastructure across the country."""
        )

        # Assignment 4: Indian Culture Project
        assignment4 = Assignment.objects.create(
            title="Classical Dance Forms of India: A Comparative Study",
            description="Create a project comparing the major classical dance forms of India - Bharatanatyam (Tamil Nadu), Kathak (North India), Kathakali (Kerala), Kuchipudi (Andhra Pradesh), Manipuri (Manipur), Odissi (Odisha), Sattriya (Assam), and Mohiniyattam (Kerala). Discuss their origins, costumes, music, and key differences.",
            rubric=project_rubric,
            reference_text="""The Sangeet Natak Akademi recognizes eight classical dance forms of India: Bharatanatyam from Tamil Nadu, Kathak from North India, Kathakali from Kerala, Kuchipudi from Andhra Pradesh, Manipuri from Manipur, Odissi from Odisha, Sattriya from Assam, and Mohiniyattam from Kerala. Each has its unique style, costume, and musical accompaniment."""
        )

        # Assignment 5: Agriculture (Punjab context)
        assignment5 = Assignment.objects.create(
            title="Green Revolution and Its Impact on Punjab Agriculture",
            description="Write a report on how the Green Revolution transformed Punjab's agriculture in the 1960s and 1970s. Discuss the introduction of high-yielding variety seeds, groundwater depletion issues, changing cropping patterns (wheat-rice cycle), and current challenges faced by Punjabi farmers.",
            rubric=report_rubric,
            reference_text="""The Green Revolution in India began in the 1960s, with Punjab being the first state to adopt high-yielding variety seeds, along with increased use of fertilizers and irrigation. This made India self-sufficient in food grains but led to environmental concerns like groundwater depletion and soil degradation in Punjab."""
        )

        self.stdout.write('[OK] Created 5 assignments')

        # Create Reference Datasets for Plagiarism Detection

        # Reference samples for Assignment 1 (Indian History)
        ReferenceDataset.objects.create(
            assignment=assignment1,
            source_label="sample_essay_1",
            content="""The Indian freedom movement was a watershed moment in world history. Under the leadership of Mahatma Gandhi, India adopted the path of non-violence and civil disobedience. The Salt March of 1930 was a pivotal event that united millions of Indians against British colonial rule. The movement inspired independence struggles across the globe and demonstrated the power of peaceful protest."""
        )

        ReferenceDataset.objects.create(
            assignment=assignment1,
            source_label="past_submission_high_score",
            content="""India's struggle for independence was not just a political movement but a social revolution that transformed Indian society. Leaders like Nehru, Bose, and Ambedkar brought different perspectives to the freedom movement. The Non-Cooperation Movement of 1920 and the Quit India Movement of 1942 were crucial phases that mobilized the masses. The legacy of this movement is visible in India's democratic institutions and secular values."""
        )

        # Reference samples for Assignment 2 (Delhi Pollution)
        ReferenceDataset.objects.create(
            assignment=assignment2,
            source_label="reference_report",
            content="""Delhi's air pollution is a complex problem requiring multi-stakeholder intervention. The primary sources include transport (28%), industries (18%), and stubble burning (varying by season). The Central Pollution Control Board monitors air quality through stations across the city. The odd-even vehicle rationing scheme, introduced by the AAP government, showed limited impact on pollution levels."""
        )

        # Reference samples for Assignment 3 (Digital India)
        ReferenceDataset.objects.create(
            assignment=assignment3,
            source_label="sample_digital_india",
            content="""The Digital India initiative has revolutionized how Indians interact with government services. With over 1 billion Aadhaar enrollments and 800 million UPI transactions monthly, India has become a global leader in digital payments. The Unified Payments Interface (UPI) has empowered small vendors and street merchants to accept digital payments, reducing cash dependency and increasing transparency in the economy."""
        )

        self.stdout.write('[OK] Created 4 reference samples for plagiarism detection')

        # Create Sample Submissions

        # High-scoring submission for Assignment 1
        submission1 = Submission.objects.create(
            assignment=assignment1,
            student_name="Priya Sharma",
            content="""The Indian freedom movement from 1857 to 1947 was a transformative period that fundamentally shaped modern India. Mahatma Gandhi's philosophy of non-violence (Satyagraha) became the cornerstone of the movement and inspired civil rights struggles worldwide. The Non-Cooperation Movement of 1920-22 saw unprecedented participation from rural India, with over 10 lakh Indians jailed.

The Salt March (Dandi March) of 1930 was a masterstroke of civil disobedience. Gandhi walked 240 miles to make salt, defying British salt laws. This simple act galvanized the nation and proved that peaceful protest could challenge the mightiest empire. Subhas Chandra Bose's Indian National Army (INA) demonstrated a militant approach, showing that the freedom movement had multiple strands.

The Quit India Movement of 1942 was the final push that convinced the British that their time in India was over. The movement saw massive participation from women, students, and workers across India. Leaders like Jawaharlal Nehru provided the intellectual framework for independent India, envisioning a secular, democratic nation with focus on scientific temper and social justice.

The partition of India in 1947 was a tragic culmination of the freedom movement, but it also led to the birth of two nations. The trauma of partition influenced India's foreign policy, leading to the non-aligned movement during the Cold War. The constitution of India, adopted in 1950, enshrined the values of the freedom movement - equality, justice, and liberty for all citizens.

In conclusion, the freedom movement left an indelible mark on modern India. It gave us our democratic institutions, our commitment to pluralism, and our belief in peaceful change. The movement's legacy continues to inspire social movements in India today, from environmental activism to anti-corruption campaigns."""
        )

        # Average submission for Assignment 2
        submission2 = Submission.objects.create(
            assignment=assignment2,
            student_name="Rahul Verma",
            content="""Air pollution in Delhi has become a major health concern. Every winter, Delhi's air quality index reaches dangerous levels. The main causes of pollution in Delhi are vehicles, industries, and crop burning. Farmers in Punjab and Haryana burn crop stubble after harvest which creates smoke that travels to Delhi.

The government has taken some steps to reduce pollution. The Graded Response Action Plan (GRAP) is implemented when pollution levels increase. This includes stopping construction work, closing schools, and reducing vehicle usage. The odd-even scheme tried to reduce cars on the road but had mixed results.

Delhi needs better public transport to reduce the number of private vehicles. The Delhi Metro has helped but more lines are needed. Electric vehicles are another solution that the government is promoting. People need to be more aware and change their habits to reduce pollution.

Tree plantation drives can help improve air quality. The Delhi government has planted many trees but they need to be protected. Industries need to follow pollution control norms strictly. Only collective action from government and citizens can solve this problem."""
        )

        # Poor submission for Assignment 3
        submission3 = Submission.objects.create(
            assignment=assignment3,
            student_name="Amit Kumar",
            content="""Digital India is good for India. It helps people use internet and phones. Now we can pay with UPI apps like PhonePe and GPay. It is very easy and fast.

Before Digital India, we had to stand in bank lines for hours. Now we can send money from home. This saves time. Aadhaar card is also part of Digital India. It helps verify identity.

The Digital India programme was started by Prime Minister Modi. It has helped during COVID when people couldn't go out. Everyone used online payments.

Startups in India are growing because of digital. Many young people are creating apps and websites. This creates jobs and helps the economy.

In conclusion, Digital India has transformed India and made life easier for citizens."""
        )

        # Good submission for Assignment 4
        submission4 = Submission.objects.create(
            assignment=assignment4,
            student_name="Sneha Reddy",
            content="""India's eight classical dance forms represent the rich cultural heritage of different states. This project compares Bharatanatyam, Kathak, Kathakali, Kuchipudi, Manipuri, Odissi, Sattriya, and Mohiniyattam.

Bharatanatyam, from Tamil Nadu, is one of the oldest classical dance forms. It originated in temples and is known for its grace, purity, and sculpturesque poses. The dance is accompanied by Carnatic music and the dancer wears temple jewelry and a specially stitched costume.

Kathak, from North India, traces its origins to the storytelling traditions of Kathakars. It evolved during the Bhakti movement and later in Mughal courts. Kathak is characterized by intricate footwork, spins, and expressive abhinaya. The costume includes a ghaghra and choli with dupatta.

Kathakali, from Kerala, is known for its elaborate costumes and makeup. Dancers dress as characters from epics like Mahabharata and Ramayana. The dance-drama uses elaborate facial expressions and mudras. It takes hours to apply the distinctive green and red makeup.

Kuchipudi, from Andhra Pradesh, combines dance with drama. It originated in the village of Kuchipudi and was traditionally performed by Brahmin men. The dance is known for its fast rhythms and graceful movements. The tarangam sequence, dancing on a brass plate, is unique to Kuchipudi.

In conclusion, each dance form represents the culture of its region while maintaining common elements of Indian classical tradition - devotion, storytelling, and rigorous technique."""
        )

        # Another submission for Assignment 5 (Punjab Agriculture)
        submission5 = Submission.objects.create(
            assignment=assignment5,
            student_name="Gurpreet Singh",
            content="""The Green Revolution transformed Punjab from a food-deficient state to the breadbasket of India. In the 1960s, under the guidance of MS Swaminathan and the support of the government, Punjab adopted high-yielding variety seeds of wheat and rice.

The introduction of Mexican wheat varieties and IRRI rice varieties dramatically increased agricultural production. Punjab's farmers, traditionally hardworking, embraced the new technology along with fertilizers and pesticides. The state's flat terrain, good soil, and established irrigation network from canals built by the British helped the revolution succeed.

However, the Green Revolution came with environmental costs. The groundwater table in Punjab is declining at alarming rates - over 100 cm per year in some districts. The wheat-rice cycle requires intensive irrigation, and farmers have replaced traditional crops like maize, pulses, and oilseeds with water-intensive crops.

The use of chemical fertilizers and pesticides has degraded soil quality and caused health issues. Cancer rates in Punjab's Malwa region are among the highest in India, attributed to pesticide contamination of water. The economic benefits of the Green Revolution are now being offset by health and environmental costs.

Today, Punjab needs a second revolution - one that focuses on sustainable agriculture. Crop diversification, organic farming, and water-saving techniques like drip irrigation are essential. The government is promoting these through schemes like the Crop Diversification Programme, but change is slow.

In summary, the Green Revolution made India self-sufficient in food but created new challenges. The future of Punjab's agriculture depends on balancing productivity with sustainability."""
        )

        # One more submission that should be flagged (similar to reference)
        submission6 = Submission.objects.create(
            assignment=assignment2,
            student_name="Saurabh Jain",
            content="""Delhi's air pollution is a complex problem requiring multi-stakeholder intervention. The primary sources include transport (28%), industries (18%), and stubble burning (varying by season). The Central Pollution Control Board monitors air quality through stations across the city. The odd-even vehicle rationing scheme, introduced by the AAP government, showed limited impact on pollution levels.

Additional factors contributing to Delhi's poor air quality include dust from construction sites, diesel generator sets, and open burning of waste. During winter months, the combination of these factors with low wind speed and temperature inversion creates a toxic blanket of smog over the city.

Health impacts are severe - children and elderly are especially vulnerable to respiratory diseases. Hospitals report increased cases of asthma, bronchitis, and other pollution-related ailments during peak pollution months. Long-term exposure reduces life expectancy and increases risk of cardiovascular diseases."""
        )

        self.stdout.write('[OK] Created 6 sample submissions')

        # Now grade all submissions
        from evaluator.services.ai_grader import grade_submission as ai_grade_submission
        from evaluator.services.plagiarism import comprehensive_plagiarism_check

        for submission in [submission1, submission2, submission3, submission4, submission5, submission6]:
            submission.max_score = sum(submission.assignment.rubric.criteria.values())

            # AI Grading
            grading_results = ai_grade_submission(submission)
            submission.relevance_score = grading_results['relevance']
            submission.total_score = grading_results['score']
            submission.feedback = grading_results['feedback']
            submission.justification = grading_results['justification']

            # Plagiarism Detection
            plagiarism_results = comprehensive_plagiarism_check(submission)
            submission.plagiarism_similarity = plagiarism_results['overall_similarity']
            submission.is_flagged = plagiarism_results['is_flagged']

            submission.save()

        self.stdout.write('[OK] Graded all submissions')

        self.stdout.write(self.style.SUCCESS('\n[OK] Demo data loaded successfully!'))
        self.stdout.write('\nSummary:')
        self.stdout.write(f'  - {Rubric.objects.count()} rubrics')
        self.stdout.write(f'  - {Assignment.objects.count()} assignments')
        self.stdout.write(f'  - {ReferenceDataset.objects.count()} reference samples')
        self.stdout.write(f'  - {Submission.objects.count()} submissions')
        self.stdout.write(f'  - {Submission.objects.filter(is_flagged=True).count()} flagged for review')
        self.stdout.write('\nYou can now visit:')
        self.stdout.write('  - Home: http://127.0.0.1:8000/')
        self.stdout.write('  - Dashboard: http://127.0.0.1:8000/dashboard')
        self.stdout.write('  - Admin: http://127.0.0.1:8000/admin')

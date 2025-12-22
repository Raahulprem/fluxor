import random
import json

class ExportVariables:
    def __init__(self):
        # self.profiles_list = [
        #     'kmqr315', 
        #     'kmqr316', 'kmqr317', 'kmqr318', 'kmqr319', 
        #     'kmqr31a', 'kmqr31b', 'kmqr31c', 'kmqr31d', 'kmqr31e', 
        #     'kmqr31f', 'kmqr31g', 'kmqr31h', 'kmqr31i'
        # ]
        self.profiles_list = [
            'knb0g6b', 
            'knb0g6d', 'knb0g6e', 'knb0g6f', 'knb0g6g', 
            'knb0g6h', 'knb0g6i', 'knb0g6j', 'knb0g6k', 'knb0g6l', 
        ]
        self.user_password = [
            {"user_name": "mai@goaudienceleads.co", "password": "Rgoaudience@333", "sender_id": "Mai", "logged_in_status": True},
            {"user_name": "mai.n@goaudienceleads.co", "password": "Rgoaudience@333", "sender_id": "Mai", "logged_in_status": True},
            {"user_name": "mai.naggar@goaudienceleads.co", "password": "Rgoaudience@333", "sender_id": "Mai", "logged_in_status": True},
            {"user_name": "mai@goaudiencemail.co", "password": "Rgoaudience@333", "sender_id": "Mai", "logged_in_status": True},
            {"user_name": "mai.n@goaudienceleads.co", "password": "Rgoaudience@333", "sender_id": "Mai", "logged_in_status": True},
            {"user_name": "mai.naggar@goaudienceleads.co", "password": "Rgoaudience@333", "sender_id": "Mai", "logged_in_status": True},
            {"user_name": "mai@goaudiencelists.com", "password": "Rgoaudience@333", "sender_id": "Mai", "logged_in_status": True},
            {"user_name": "mai.n@goaudiencelists.com", "password": "Rgoaudience@333", "sender_id": "Mai", "logged_in_status": True},
            {"user_name": "mai.n@goaudiencehub.com", "password": "Rgoaudience@333", "sender_id": "Mai", "logged_in_status": True},
            {"user_name": "mai@goaudiencehub.com", "password": "Rgoaudience@333", "sender_id": "Mai", "logged_in_status": True},
            {"user_name": "mai.naggar@goaudiencehub.com", "password": "Rgoaudience@333", "sender_id": "Mai", "logged_in_status": True},
            {"user_name": "mai.n@goaudiencehub.co", "password": "Rgoaudience@333", "sender_id": "Mai", "logged_in_status": True},
            {"user_name": "mai@goaudiencehub.co", "password": "Rgoaudience@333", "sender_id": "Mai", "logged_in_status": True},
            {"user_name": "mai.naggar@goaudiencehub.co", "password": "Rgoaudience@333", "sender_id": "Mai", "logged_in_status": True}
        ]
         
        self.greeting_templates = [
            'Hey there, {first_name}',
            'Hello there, {first_name}',
            'Hi {first_name},',
            'Hey {first_name},',
            'Hello {first_name},',
            'Hi there, {first_name}',
        ] 
        self.initial_mail_body_x_1 = [
            "We’ve been helping",
            "We’ve partnered with",
            "We’ve been working with"
        ]
        self.initial_mail_body_x_2 = [
            "improve their ROI",
            "boost their returns",
            "increase their results"
        ]
        self.initial_mail_body_x_3 = [
            "saw a 57% decrease",
            "achieved a 57% reduction",
            "experienced a 57% drop"
        ]
        self.initial_mail_body_x_4 = [
            "from $0.80 to $0.34",
            "cutting their CPA from $0.80 to $0.34"
        ]
        self.initial_mail_body = '''{initial_mail_body_x_1} companies like Socialistics to {initial_mail_body_x_2} with AI-driven custom audiences.They {initial_mail_body_x_3} in CPA, {initial_mail_body_x_4} in just 50 days.'''
        self.initial_mail_cta_templates = ["Interested in seeing how", 'Curious to see if', 'Want to know if', 'Worth a chat?']
        self.closing_templates = [
            "Best,",
            "Kind regards,",
            "Sincerely,",
            "Talk soon,",
            "Thanks,"
        ]
        self.closing_info = '''{sender_id}
Co-founder, GoAudience
https://www.goaudience.com'''
        self.initial_mail_no_response_templates = [
            'just send a "No" and I won’t bother you again.',
            'just send a "No" and you won\'t get another email from me.',
            'just send a "No" and we\'ll respect your space.',
            'just send a "No" and we won\'t reach out again.',
            'just send a "No" and you’ll not hear from us again.'
        ]
        self.followup_body = [
            "Is the above/below a bad idea?",
            "Any thoughts here?",
            "Making sure this doesn't get buried.",
            "Did you get time to read my last email?",
            "Getting this mail on top of your list."
        ]
        self.followup_unsubscribe_templates = [
            'Reply "unsubscribe" and we\'ll respect your space.',
            'Reply "unsubscribe" and we won\'t reach out again.',
            'Reply "unsubscribe" and you’ll not hear from us again.'
        ]
        self.final_followup_body = '''
If we could help you sign more clients for (Company Name) on a 100% performance basis, would that be something of interest?

Let me know and I’d be happy to share a link of video testimonials of similar companies we’ve done this for.

        '''
        self.final_followup_cta = [
            "Let me know if this is something you'd be interested in.",
            "Would you be interested in hearing more about this?",
            "Would you be interested in hearing more about this {first_name}?",
            "Is this something you would be interested in hearing more about?",
            "Open to a quick call?",
            "How does me sending a little more information sound?",
            "Can I send you more info?",
            "Open to hearing more?",
            "Would you be open to hearing more about it?",
            "Sounds interesting? If yes, let's chat.",
            "Is this something you'd be interested in?",
            "Interested in hearing more? If yes, let's chat.",
            "Worth a chat?",
            "Let me know a good time for a quick call?"
        ]
        self.subject_templates = [
            # 'total TAM of your customers',
            # 'total buyer list of your customers',
            # "question on your customers total TAM",
            # "total buyer report",
            # "Thoughts on this, connecting with {first_name}",
            # "{first_name} <> Meeting booked"
            "Unlock Your Athletes’ Full Potential",
            "Maximize Recovery with Precision Data",
            "Data-Driven Insights for Unstoppable Athletes",
            "Science + Training: The Winning Formula",
        ]
        
    
    def get_random_template(self, templates):
        return random.choice(templates)
    
            
        
    # Function to convert $$LinkName:URL$$ into HTML <a> tag in JavaScript
    def convert_link_placeholders(self, text):
        while "$$" in text:
            start = text.index("$$")
            end = text.index("$$", start + 2)
            placeholder = text[start + 2:end]
            
            # Ensure we only split the placeholder into two parts, no more.
            link_name, link_url = placeholder.split(":", 1)
            
            # Convert to JavaScript DOM manipulation code
            link_js = f'var link = document.createElement("a"); link.href = "{link_url.strip()}"; link.textContent = "{link_name.strip()}"; p.appendChild(link);'
            text = text[:start] + link_js + text[end + 2:]
        
        return text
    
    # Function to split text into paragraphs and generate JavaScript for each paragraph
    def split_into_paragraphs_js(self, text):
        paragraphs = text.split("\n")
        js_code = ""
        try:
            for i, paragraph in enumerate(paragraphs):
                if paragraph.strip():  # If it's not an empty line
                    js_code += f'var p{i+1} = document.createElement("p");'
                    # Replace links and append text to the paragraph
                    paragraph_with_links = self.convert_link_placeholders(paragraph.strip())
                    js_code += f'p{i+1}.appendChild(document.createTextNode("{paragraph_with_links.strip()}"));'
                    # js_code += f'p{i+1}.appendChild(document.createTextNode("{paragraph.strip()}"));\n'
                    js_code += f'bodyElement.appendChild(p{i+1});'
        except Exception as e:
            print(e)

        return js_code
    
    def generate_initial_mail(self, mailing_detail, sender_id):
        mail_subject = self.get_random_template(self.subject_templates).format(first_name= mailing_detail["first_name"].split(" ")[0], position= mailing_detail["position"], sender_id=sender_id)
        mail_greetings = self.get_random_template(self.greeting_templates).format(first_name= mailing_detail["first_name"].split(" ")[0])
        mail_body = self.initial_mail_body.format(first_name= mailing_detail["first_name"].split(" ")[0], position= mailing_detail["position"], initial_mail_body_x_1=self.get_random_template(self.initial_mail_body_x_1), initial_mail_body_x_2=self.get_random_template(self.initial_mail_body_x_2),initial_mail_body_x_3=self.get_random_template(self.initial_mail_body_x_3), initial_mail_body_x_4=self.get_random_template(self.initial_mail_body_x_4))
        mail_cta = self.get_random_template(self.initial_mail_cta_templates).format(first_name= mailing_detail["first_name"].split(" ")[0], position= mailing_detail["position"])
        mail_closing = self.get_random_template(self.closing_templates)
        mail_closing_info = self.closing_info.format(sender_id=sender_id)
        mail_unsubscribe = self.get_random_template(self.initial_mail_no_response_templates)
        
        import random

        template = self.get_random_template([
            """{Most athletic programs|Many athletic teams|A majority of sports programs} {rely on intuition|use instinct|depend on gut feelings} or {traditional methods|conventional techniques|old-school strategies}, {which can leave key performance gaps unnoticed|potentially overlooking crucial performance gaps|missing out on critical performance data}.

At {Stride Performance|Stride|our company}, we {combine|integrate|use} {cutting-edge tools|state-of-the-art equipment|innovative technology} like {HumanTrak|HumanTrak Smart Speed|our HumanTrak system} and {ForceDecks|ForceDecks technology|ForceDecks platform} to {deliver|provide|offer} {real-time data|live insights|up-to-the-minute metrics} and {insights|analysis|actionable data} that {help athletes train smarter, not just harder|allow athletes to train more efficiently, not just intensely|support athletes in training intelligently, not merely harder}. We {provide|offer|deliver} {individualized assessments|personalized evaluations|customized analysis} that {enable tailored programs|create bespoke training programs|help build personalized training regimens} for {maximum impact|optimal performance|enhanced results}.

{Let’s connect for 10 minutes|Can we have a quick 10-minute call|Would you be open to a 10-minute chat} to {explore how we can elevate your team’s performance|see how we can boost your team’s results|discuss how we can take your team’s performance to the next level}.

{Best|Kind regards|All the best},
Karim Zaki  
Stride Performance
""", 
"""{Athletic performance|Athlete performance|Sports performance} {shouldn’t be a guessing game|isn't something to guess about|shouldn't rely on guesswork}. {Without precise data|Without accurate insights|Lacking precise metrics}, {athletes|your athletes|players} {may be missing|could be losing|are possibly overlooking} {critical opportunities|important chances|key moments} to {recover faster|speed up recovery|heal quicker}, {avoid injury|prevent injuries|stay injury-free}, and {improve their overall performance|enhance their results|boost their overall output}.

{Stride Performance|Stride|Our team at Stride Performance} {offers|provides|delivers} {data-driven insights|insights backed by data|analytics-based insights} {using|through|with} advanced technologies like {HumanTrak Smart Speed|our HumanTrak Smart Speed system|the HumanTrak Smart Speed platform} and {ForceDecks|the ForceDecks system|ForceDecks technology}. We {assess|evaluate|analyze} each {athlete|individual|player} with {precision|accuracy|care}, {providing|offering|delivering} {personalized training strategies|tailored training plans|customized training approaches} to {ensure faster recovery|speed up recovery|accelerate recovery} and {optimized performance|maximize results|enhance performance}.

I’d {love to share|be happy to discuss|like to show} how Stride can {help your team reach new heights|take your team's performance to the next level|boost your team's results}. {Can we schedule a brief chat?|Are you available for a quick call?|Would you be open to a short conversation?}

{Best|Kind regards|All the best},
Karim Zaki  
Stride Performance""", 
# """{Is A/B testing one of your favorite tasks?|Do you enjoy A/B testing?|Is A/B testing something you look forward to?} {I didn’t think so!|Didn’t think so!|I doubt it!}

# {How do you currently determine|How are you figuring out|What’s your method for figuring out} the messaging for your creatives?  
# We’re helping agencies {achieve|get|reach} instant customer discovery {in minutes|within minutes}—without {wasting|spending|losing} weeks on research or {tedious|time-consuming|exhausting} A/B testing.

# The best part? {It’s completely free!|It’s 100% free!|It doesn’t cost a thing!}

# Is this something {you’d be interested in|you might want to explore|that could help you out}?

# Best regards,  
# Mai"""
])

        # Function to replace the variable parts with random choices
        def replace_random(text):
            while "{" in text:
                start = text.index("{")
                end = text.index("}", start)
                options = text[start + 1:end].split("|")
                choice = random.choice(options)
                text = text[:start] + choice + text[end + 1:]
            return text

        # Replace variable parts
        email_body = replace_random(template)
        
        email_body = mail_greetings + "\n\n" + email_body
        
        js = """
            var bodyElement = arguments[0];
            var p1 = document.createElement("p");
            p1.appendChild(document.createTextNode("Hey there, {first_name}"));


            var p3 = document.createElement("p");
            p3.appendChild(document.createTextNode("I know this is out of the blue, but I’m not here to sell. I simply wanted to share a tool we built—and it’s free."));

            
            var p4 = document.createElement("p");
            p4.appendChild(document.createTextNode("No need for a deep dive, but it provides you with a detailed report of your total buyers in the U.S., using real purchasing data."));

            
            // Create paragraph 2 with a link
            var p5 = document.createElement('p');
            var link = document.createElement('a');
            link.href = 'https://radar.goaudience.com/?utm_source=google&utm_medium=email&utm_campaign=sale&utm_content=audience_radar';
            link.textContent = 'Audience Radar';
            p5.appendChild(document.createTextNode('Here’s the link: '));
            p5.appendChild(link);
        
            
            var p6 = document.createElement("p");
            p6.appendChild(document.createTextNode("Hope this is useful for your customer discovery and total addressable market."));
            
            
            var p7 = document.createElement("p");
            p7.appendChild(document.createTextNode("Best,"));
            
            var p8 = document.createElement("p");
            p8.appendChild(document.createTextNode("Mai"));
            
            
            bodyElement.appendChild(p1);
            bodyElement.appendChild(p3);
            bodyElement.appendChild(p4);
            bodyElement.appendChild(p5);
            bodyElement.appendChild(p6);
            bodyElement.appendChild(p7);
            bodyElement.appendChild(p8);
        """.format(first_name= mailing_detail["first_name"].split(" ")[0])

        # Step 3: Convert the email body into paragraphs with JavaScript
        # js_code += self.split_into_paragraphs_js(email_body)
                

            
        # mail_content = mail_greetings + "\n\n" + mail_body + "\n" + mail_cta + "\n\n" + mail_closing + "\n" + mail_closing_info + "\n\n\n" + mail_unsubscribe
        
        return {"mail_subject": mail_subject, "mail_content": email_body, "mail_to": mailing_detail["email"],}
    
    def generate_followup_mail(self, mailing_detail):
        mail_greetings = self.get_random_template(self.greeting_templates).format(first_name= mailing_detail["first_name"].split(" ")[0])
        mail_body = self.get_random_template(self.followup_body)
        mail_closing = self.get_random_template(self.closing_templates)
        mail_closing_info = self.closing_info.format(sender_id=mailing_detail["sender_id"])
        mail_unsubscribe = self.get_random_template(self.followup_unsubscribe_templates)


        template = """{Did you try|Have you tried|Have you given a shot to} Audience Radar? With a {quick|simple|brief} description of your brand, it can {show you|reveal|tell you} exactly {who you should be targeting|the audience you should focus on|the ideal audience}—without the {guesswork|trial and error|random guessing} or {A/B testing|tedious testing}.

All you need to do is {describe|input|add} your brand, and it’ll {provide|generate|give you} the target audience {details|segments|insights}.

{Try Audience Radar Free|Get started with Audience Radar for free|Use Audience Radar for free}

If you have any {questions|queries|doubts} or would like to {know more|learn more|find out more}, feel free to {reach out|get in touch|drop me a message}!

Best regards,  
Mai  
Co-founder, GoAudience
        """

        # Function to replace the variable parts with random choices
        def replace_random(text):
            while "{" in text:
                start = text.index("{")
                end = text.index("}", start)
                options = text[start + 1:end].split("|")
                choice = random.choice(options)
                text = text[:start] + choice + text[end + 1:]
            return text

        # Replace variable parts
        email_body = replace_random(template)
        
        # Replace the placeholder {{first_name}} with a random or specified name
        email_body = mail_greetings + "\n\n" + email_body

        # mail_content = mail_greetings + "\n\n" + mail_body + "\n\n"  + mail_closing + "\n" + mail_closing_info + "\n\n\n" + mail_unsubscribe
        
        return {"mail_content": email_body, "mail_to": mailing_detail["email"],}
    
    
    def generate_final_followup_mail(self, mailing_detail):
        mail_greetings = self.get_random_template(self.greeting_templates).format(first_name= mailing_detail["first_name"].split(" ")[0])
        mail_body = (self.final_followup_body)
        mail_cta = self.get_random_template(self.final_followup_cta).format(first_name= mailing_detail["first_name"].split(" ")[0], position= mailing_detail["position"],company_name= mailing_detail["company_name"])
        mail_closing = self.get_random_template(self.closing_templates)
        mail_closing_info = self.closing_info.format(sender_id=mailing_detail["sender_id"])
        
        mail_content = mail_greetings + "\n" + mail_body + "\n" + mail_cta + "\n" + mail_closing + "\n\n\n" + mail_closing_info
        
        return {"mail_content": mail_content, "mail_to": mailing_detail["email"],}

        

    def get_profiles_list(self):
        return self.profiles_list

    def get_user_password(self):
        return self.user_password


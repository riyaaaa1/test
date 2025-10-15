# Input: Multiline string of items
raw_input = """
CRM
DEAL
CALL
CALL_SUMMARY
CALL_TRUNK
CALL_EXTENSION
CALL_QUEUE
CALL_OUTBOUND
CRM_CALL_ANALYSIS
CUSTOMER_GROUP
MASTER
MODULE_INFORMATION
USER
SMM
CHAT
MESSAGE
CONVERSATION
COMMENT
PROFILE
POST
PROFILE_GROUP
POST_CATEGORY
PUBLISH
PUBLISH_POST
POST_PLANNER
SOCIALS
SOCIAL_CONNECT
SOCIAL_SETUP

"""

# Processing - Double Quote
items = raw_input.strip().split('\n')
quoted_items = [f'"{item}"' for item in items]
result = ', '.join(quoted_items)

# Processing - Single Quote
items = raw_input.strip().split('\n')
quoted_items = [f"'{item}'" for item in items]
result1 = ', '.join(quoted_items)

# Output
print('\nDouble Quotes:', result)
print('\nSingle Quotes:' ,result1)

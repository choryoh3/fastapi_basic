from fastapi import APIRouter
router = APIRouter()

# Get all contacts
@router.get("/contacts")
async def get_contacts_all():
    pass

# Create a new contact
@router.post("/contacts")
async def create_contact():
    pass
# Get a specific contact by ID
@router.get("/contacts/{contact_id}")
async def get_contact_by_id(contact_id: int):
    pass
# Update a contact
@router.put("/contacts/{contact_id}")
async def update_contact(contact_id: int):
    pass
# Delete a contact
@router.delete("/contacts/{contact_id}")
async def delete_contact(contact_id: int):
    pass
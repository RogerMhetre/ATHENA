using TMPro;
using UnityEngine;

public class Chapter3Scene1DialogueManager : MonoBehaviour
{
    public SceneTransition sceneTransition;
    public TextMeshProUGUI dialogueText;


    public GameObject socialEngineeringSlide;
    public GameObject phishingSlide;
    public GameObject tailgatingSlide;
    public GameObject shoulderSurfingSlide;
    public GameObject pretextingSlide;
    public GameObject summarySlide;

    private int dialogueIndex = 0;

    string[] dialogues =
    {
        // Image 1 — Social Engineering
        "Teacher: Before we learn about different cyber attacks, remember one important thing — sometimes the weakest point isn't the computer... it's the person using it.",
        "Teacher: Attackers can manipulate people into revealing information or doing something that puts their security at risk.",

        // Image 2 — Phishing
        "Teacher: Phishing is one of the most common ways attackers trick people. They make a message or website look like it came from someone you trust.",
        "Teacher: So before clicking a link or entering your password, always check who sent it and where the link actually takes you.",

        // Image 3 — Tailgating
        "Teacher: Cybersecurity isn't only about computers. Physical access matters too.",
        "Teacher: If someone follows an authorized employee through a secure door without proper access, that is a social engineering technique called tailgating.",

        // Image 4 — Shoulder Surfing
        "Teacher: You might think your password is safe because you haven't shared it with anyone.",
        "Teacher: But what if someone simply watches you type it? That's why you should always be careful when entering sensitive information in public places.",

        // Image 5 — Pretexting
        "Teacher: Another technique is pretexting, where the attacker creates a believable story before asking you for information.",
        "Teacher: For example, someone might pretend to be from IT support and give you a convincing reason to reveal your password.",

        // Image 6 — Summary
        "Teacher: So, remember that social engineering attacks depend heavily on human trust and behavior.",
        "Teacher: Phishing, tailgating, shoulder surfing and pretexting may look different, but the goal is the same — tricking people into compromising security."
    };

    void Start()
    {
        UpdateDialogue();
    }

    void Update()
    {
        if (Input.GetKeyDown(KeyCode.E))
        {
            dialogueIndex++;

            if (dialogueIndex < dialogues.Length)
            {
                UpdateDialogue();
            }
            else
            {
                sceneTransition.LoadNextScene("Chapter3Scene2");
            }
        }
    }

    void UpdateDialogue()
    {
        dialogueText.text = dialogues[dialogueIndex];

        // Disable all slides
        socialEngineeringSlide.SetActive(false);
        phishingSlide.SetActive(false);
        tailgatingSlide.SetActive(false);
        shoulderSurfingSlide.SetActive(false);
        pretextingSlide.SetActive(false);
        summarySlide.SetActive(false);

        // Select slide
        if (dialogueIndex <= 1)
        {
            socialEngineeringSlide.SetActive(true);
        }
        else if (dialogueIndex <= 3)
        {
            phishingSlide.SetActive(true);
        }
        else if (dialogueIndex <= 5)
        {
            tailgatingSlide.SetActive(true);
        }
        else if (dialogueIndex <= 7)
        {
            shoulderSurfingSlide.SetActive(true);
        }
        else if (dialogueIndex <= 9)
        {
            pretextingSlide.SetActive(true);
        }
        else
        {
            summarySlide.SetActive(true);
        }
    }
}
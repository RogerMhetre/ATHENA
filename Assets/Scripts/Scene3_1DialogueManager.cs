using TMPro;
using UnityEngine;
using UnityEngine.SceneManagement;

public class Chapter3Scene1DialogueManager : MonoBehaviour
{
    [Header("Dialogue UI")]
    public TextMeshProUGUI dialogueText;

    [Header("Teaching Slides")]
    public GameObject socialEngineeringSlide;
    public GameObject phishingSlide;
    public GameObject tailgatingSlide;
    public GameObject shoulderSurfingSlide;
    public GameObject pretextingSlide;
    public GameObject summarySlide;

    [Header("Next Scene")]
    public string nextSceneName = "scene3.2";

    private int dialogueIndex = 0;
    private bool isTransitioning = false;

    private readonly string[] dialogues =
    {
        // Social Engineering
        "Teacher: Before we learn about different cyber attacks, remember one important thing — sometimes the weakest point isn't the computer... it's the person using it.",
        "Teacher: Attackers can manipulate people into revealing information or doing something that puts their security at risk.",

        // Phishing
        "Teacher: Phishing is one of the most common ways attackers trick people. They make a message or website look like it came from someone you trust.",
        "Teacher: So before clicking a link or entering your password, always check who sent it and where the link actually takes you.",

        // Tailgating
        "Teacher: Cybersecurity isn't only about computers. Physical access matters too.",
        "Teacher: If someone follows an authorized employee through a secure door without proper access, that is a social engineering technique called tailgating.",

        // Shoulder Surfing
        "Teacher: You might think your password is safe because you haven't shared it with anyone.",
        "Teacher: But what if someone simply watches you type it? That's why you should always be careful when entering sensitive information in public places.",

        // Pretexting
        "Teacher: Another technique is pretexting, where the attacker creates a believable story before asking you for information.",
        "Teacher: For example, someone might pretend to be from IT support and give you a convincing reason to reveal your password.",

        // Summary
        "Teacher: So, remember that social engineering attacks depend heavily on human trust and behavior.",
        "Teacher: Phishing, tailgating, shoulder surfing and pretexting may look different, but the goal is the same — tricking people into compromising security."
    };

    private void Start()
    {
        dialogueIndex = 0;
        isTransitioning = false;

        if (dialogueText == null)
        {
            Debug.LogError(
                "Dialogue Text is not assigned in the Inspector!"
            );

            enabled = false;
            return;
        }

        UpdateDialogue();
    }

  private void Update()
{
    if (isTransitioning)
        return;

    // W = Previous dialogue
    if (Input.GetKeyDown(KeyCode.W))
    {
        Debug.Log("W pressed");

        if (dialogueIndex > 0)
        {
            dialogueIndex--;
            UpdateDialogue();
            Debug.Log("Previous dialogue index: " + dialogueIndex);
        }

        return;
    }

    // E = Next dialogue
    if (Input.GetKeyDown(KeyCode.E))
    {
        Debug.Log("E pressed");

        if (dialogueIndex < dialogues.Length - 1)
        {
            dialogueIndex++;
            UpdateDialogue();
        }
        else
        {
            GoToNextScene();
        }
    }
}
    private void UpdateDialogue()
    {
        if (dialogues == null ||
            dialogueIndex < 0 ||
            dialogueIndex >= dialogues.Length)
        {
            return;
        }

        // Update dialogue text.
        dialogueText.text = dialogues[dialogueIndex];

        // Hide all slides before showing the correct one.
        SetSlideActive(socialEngineeringSlide, false);
        SetSlideActive(phishingSlide, false);
        SetSlideActive(tailgatingSlide, false);
        SetSlideActive(shoulderSurfingSlide, false);
        SetSlideActive(pretextingSlide, false);
        SetSlideActive(summarySlide, false);

        // Show the slide associated with the current dialogue.
        if (dialogueIndex <= 1)
        {
            SetSlideActive(socialEngineeringSlide, true);
        }
        else if (dialogueIndex <= 3)
        {
            SetSlideActive(phishingSlide, true);
        }
        else if (dialogueIndex <= 5)
        {
            SetSlideActive(tailgatingSlide, true);
        }
        else if (dialogueIndex <= 7)
        {
            SetSlideActive(shoulderSurfingSlide, true);
        }
        else if (dialogueIndex <= 9)
        {
            SetSlideActive(pretextingSlide, true);
        }
        else
        {
            SetSlideActive(summarySlide, true);
        }
    }

    private void SetSlideActive(GameObject slide, bool active)
    {
        if (slide != null)
        {
            slide.SetActive(active);
        }
    }

    private void GoToNextScene()
    {
        if (isTransitioning)
            return;

        if (!Application.CanStreamedLevelBeLoaded(nextSceneName))
        {
            Debug.LogError(
                "Cannot load scene '" + nextSceneName +
                "'. Check the exact scene name and Build Profiles Scene List."
            );

            return;
        }

        isTransitioning = true;

        Debug.Log("Loading next scene: " + nextSceneName);

        SceneManager.LoadScene(nextSceneName);
    }
}
using TMPro;
using UnityEngine;
using UnityEngine.SceneManagement;

public class DialogueManager : MonoBehaviour
{
    public Transform player;
    public Transform laptopPoint;

    public GameObject emailPanel;

    public GameObject normalCharacter;
    public GameObject happyCharacter;
    public GameObject thinkingCharacter;

    private bool isMoving = false;
    private bool emailOpened = false;

    public TextMeshProUGUI dialogueText;

    private int dialogueIndex = 0;

    string[] dialogues =
    {
        "Another day...\nRaj : Let's check my emails before college.",
        "Looks like I received a new email.",
        "Waaahhh!!! Finally my Scholarship is approved!",
        "Hmmmm... This is really strange.",
        "I should ask my friend about it."
    };

    void Start()
    {
        dialogueText.text = dialogues[0];

        if (emailPanel != null)
            emailPanel.SetActive(false);

        // Initial Expression
        normalCharacter.SetActive(true);
        happyCharacter.SetActive(false);
        thinkingCharacter.SetActive(false);
    }

    void Update()
    {
        if (Input.GetKeyDown(KeyCode.E))
        {
            // Dialogue 1 -> Dialogue 2
            if (dialogueIndex == 0)
            {
                dialogueIndex = 1;
                dialogueText.text = dialogues[1];
            }

            // Dialogue 2 -> Walk to Laptop
            else if (dialogueIndex == 1)
            {
                isMoving = true;
                dialogueIndex = 2;
            }

            // Email Open -> Scholarship Approved
            else if (emailOpened && dialogueIndex == 2)
            {
                emailPanel.SetActive(false);

                normalCharacter.SetActive(false);
                happyCharacter.SetActive(true);
                thinkingCharacter.SetActive(false);

                dialogueText.text = dialogues[2];
                dialogueIndex = 3;
            }

            // Scholarship Approved -> Strange
            else if (dialogueIndex == 3)
            {
                normalCharacter.SetActive(false);
                happyCharacter.SetActive(false);
                thinkingCharacter.SetActive(true);

                dialogueText.text = dialogues[3];
                dialogueIndex = 4;
            }

            // Strange -> Ask Friend
            else if (dialogueIndex == 4)
            {
                dialogueText.text = dialogues[4];
                dialogueIndex = 5;
            }

            // Load Classroom Scene
            else if (dialogueIndex == 5)
            {
                SceneManager.LoadScene("Scene_02_Classroom");
            }
        }

        if (isMoving)
        {
            Vector3 targetPos = new Vector3(
                laptopPoint.position.x,
                laptopPoint.position.y,
                player.position.z
            );

            player.position = Vector3.MoveTowards(
                player.position,
                targetPos,
                3f * Time.deltaTime
            );

            if (Vector3.Distance(player.position, targetPos) < 0.1f)
            {
                isMoving = false;

                emailPanel.SetActive(true);
                emailOpened = true;
            }
        }
    }
}
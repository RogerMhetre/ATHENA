using TMPro;
using UnityEngine;
using System.Collections;
using UnityEngine.UI;

public class Scene3DialogueManager : MonoBehaviour
{
    public TextMeshProUGUI dialogueText;

    public GameObject brightLight;

    public GameObject mainNormal;
    public GameObject mainTableNormal;
    public GameObject mainTableWorried;
    public GameObject callFromFriend;

    public GameObject friendBedroomBG;
    public GameObject friendBedroomTalking;

    public GameObject mainHomePhoneCall;

    public GameObject browserError;
    public GameObject mainStandingWorried;
    public GameObject athenaAppear;

    private int dialogueIndex = 0;
    private bool athenaEntranceStarted = false;

    string[] dialogues =
    {
        "Ahh! Damnn it was a pretty boring day….Ahh let me complete my assignments instead of wasting my time",

        "(The user opens his laptop and starts working on his assignments)",

        "Aaai ggg!! Whats wrong with my laptop..Its dang slowww",

        "(The user finds that some of his assignment files are missing)",

        "Waitt!!!! I did not delete these files.. Where the heck these files went.",

        "(Call from Friend2)",

        "Friend2 : Helloo",

        "User : Heyy Broooo",

        "Friend2 : Dudeee!!! What are you doing",

        "User : Whatttt??",

        "Friend2 : U have sent screenshots of ur Capstone Report to mee",

        "User : What is happeingg!!! I am not doing thissss.. These are my private filess..I should see something before its too late",

        "Friend2 : Yeaa Take caree broo",

        "User : Yess!! Bbye (Hangs up the call)",

        "(The user opens the college website)",

        "User : Areyy yarr!!! Why this is so sloww",

        "Browser : Service unreachable",

        "User : Devaaa!!! What is happening with mee…My files are deleted.. My Project is leaked andd noww nowww I cannot access my college websiteeee….",

        "(The room shines with a bright lightttt ATHENA appears)"
    };

    void Start()
    {
        if (brightLight != null)
        {
            Image light = brightLight.GetComponent<Image>();

            if (light != null)
            {
                Color c = light.color;
                c.a = 0f;
                light.color = c;
            }

            brightLight.SetActive(false);
        }

        if (athenaAppear != null)
            athenaAppear.SetActive(false);

        UpdateDialogue();
    }

    void Update()
    {
        // E KEY - FORWARD
        if (Input.GetKeyDown(KeyCode.E))
        {
            NextDialogue();
        }

        // Q KEY - BACKWARD
        if (Input.GetKeyDown(KeyCode.Q))
        {
            PreviousDialogue();
        }
    }

    void NextDialogue()
    {
        if (dialogueIndex < dialogues.Length - 1)
        {
            dialogueIndex++;
            UpdateDialogue();
        }
        else
        {
            // Stay on the final dialogue
            UpdateDialogue();
        }
    }

    void PreviousDialogue()
    {
        if (dialogueIndex > 0)
        {
            dialogueIndex--;
            UpdateDialogue();
        }
    }

    IEnumerator AthenaEntrance()
    {
        if (brightLight == null || athenaAppear == null)
            yield break;

        Image light = brightLight.GetComponent<Image>();

        if (light == null)
            yield break;

        brightLight.SetActive(true);
        athenaAppear.SetActive(false);

        Color c = light.color;
        c.a = 0f;
        light.color = c;

        // Fade In
        while (c.a < 1f)
        {
            c.a += Time.deltaTime * 2f;
            c.a = Mathf.Clamp01(c.a);

            light.color = c;

            yield return null;
        }

        yield return new WaitForSeconds(1.5f);

        athenaAppear.SetActive(true);

        // Fade Out
        while (c.a > 0f)
        {
            c.a -= Time.deltaTime * 2f;
            c.a = Mathf.Clamp01(c.a);

            light.color = c;

            yield return null;
        }

        light.color = c;
        brightLight.SetActive(false);
    }

    void UpdateDialogue()
    {
        dialogueText.text = dialogues[dialogueIndex];

        // Hide all characters and scene elements
        mainNormal.SetActive(false);
        mainTableNormal.SetActive(false);
        mainTableWorried.SetActive(false);
        callFromFriend.SetActive(false);

        friendBedroomBG.SetActive(false);
        friendBedroomTalking.SetActive(false);

        mainHomePhoneCall.SetActive(false);

        browserError.SetActive(false);
        mainStandingWorried.SetActive(false);
        athenaAppear.SetActive(false);

        if (brightLight != null)
            brightLight.SetActive(false);

        switch (dialogueIndex)
        {
            case 0:
                mainNormal.SetActive(true);
                break;

            case 1:
                mainTableNormal.SetActive(true);
                break;

            case 2:
            case 3:
            case 4:
                mainTableWorried.SetActive(true);
                break;

            case 5:
                callFromFriend.SetActive(true);
                break;

            // Friend speaking
            case 6:
            case 8:
            case 10:
            case 12:
                friendBedroomBG.SetActive(true);
                friendBedroomTalking.SetActive(true);
                break;

            // User speaking
            case 7:
            case 9:
            case 11:
            case 13:
                mainHomePhoneCall.SetActive(true);
                break;

            case 14:
            case 15:
                mainTableWorried.SetActive(true);
                break;

            case 16:
                browserError.SetActive(true);
                break;

            case 17:
                mainStandingWorried.SetActive(true);
                break;

            case 18:
                if (!athenaEntranceStarted)
                {
                    athenaEntranceStarted = true;
                    StartCoroutine(AthenaEntrance());
                }
                else
                {
                    athenaAppear.SetActive(true);
                }
                break;
        }
    }
}